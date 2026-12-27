# 不用开缝速率的固定球谱响应

**研究推导，待复核。** 三维最近邻自由 XY 的伸缩不动磁聚点，使用[完整物理径向能量](../fixed/group.md)及[补片的低能测试](filter.md)。把全部有界几何放到同一只单位盘紧内。记 $M$ 为单位盘代数，$\Omega$ 为真空，$\Delta$ 为相应模算子。记
$$
    J=\Delta^{1/4},\qquad J'=\Delta^{-1/4},\qquad
    E_l=\mathbf1_{[0,l]}(D_{\rm p}),\qquad
    \mathfrak j=\text{单位盘模共轭}.
$$
$J,J'$ 也用于算子，指作用在它的真空向量上。假设[远端测量的模估计 (1)](../selection/remote.md)。以下的 $l$ 固定，可任意大。

## 一侧无界的普通互信息

若 $\mathcal A,\mathcal B$ 是正距两片，且 $\mathcal B$ 含整个单位盘外部，例如内盘与更大同心盘外部，则[普通互信息的一阶向量](score.md)满足
$$
       G(\mathcal A:\mathcal B)\in
          \overline{\{Z\Omega:Z=Z^*\in\mathcal B'\}}
          \ \subseteq\ \overline{M_{\rm sa}\Omega}.                \tag{1}
$$
这里是实闭包，故仍可使用单位盘内 $J$ 的收缩界。

确实对自伴 $Y\in\mathcal B$，在任一有限矩阵读数上用 $\exp(itY)\Omega$，等于把第二端读数作内共轭后应用于真空。互信息因此至多为 $I=I(\mathcal A:\mathcal B)$，产品上盖仍有同一常数 $K$。两份参考不同可先分别平均，$K$ 至多乘四。取 $\|Y\|\le1$。对真空损失为 $\delta$ 的一份近最优读数应用[实际端点一阶式](first.md)及[等距像的一阶向量 (1)](score.md#同一线性读数)，得
$$
  2 t\operatorname{Re}\langle G,iY\Omega\rangle
     \le \delta+o_{\delta\to0}(|t|)
                   + C t^2(1+\log(K/|t|)).
$$
先送 $\delta$ 到零，再令 $t$ 从两侧趋零，得 $\operatorname{Im}\langle G,Y\Omega\rangle=0$。由真空循环分离，$\mathcal B_{\rm sa}\Omega$ 的辛正交为 $\overline{\mathcal B'_{\rm sa}\Omega}$，这是 Tomita 图取伴随的等式。再用[盘的精确对偶](exact.md)得 (1)。两侧本来紧含于单位盘时，有限试验压回的自伴向量已给出 $G\in\overline{M_{\rm sa}\Omega}$。

## 同一片的全部低带

在[两处正离开口](conditional.md#有隙条件信息) $C=\delta_D(A:B)$ 中取一条合格切口，删去宽 $s$ 的缝。四个正距互信息的有号一阶向量和记为 $G_s$，取[同一符号](filter.md#在真实有隙条件信息上的量词)。设
$$
 g_s(Y)=\langle Y\Omega,G_s\rangle
       =\langle J'Y,JG_s\rangle,\qquad Y=Y^*\in M',\quad\omega(Y)=0 .
$$
由实闭包这是实数。$g(Y)$ 取[未开缝的真实一阶响应](effect.md)。[开口比较 (7)](filter.md#在真实有隙条件信息上的量词)的同一证明给
$$
      |g_s(Y)-g(Y)|
        \le C_0\big(\sqrt{\eta_s}\|J'Y\|+\eta_s\|Y\|\big),\qquad
          \eta_s=\delta_{D\setminus W_s}(AB:W_s)\longrightarrow0 .
                                                                    \tag{2}
$$
下文**不要求** $\eta_s$ 有任何给定速率。所用的[模估计](../selection/remote.md)是某个 $\alpha>0$ 及 $K$ 使
$$
              |g_s(Y)|\le K\|J'Y\|^\alpha\|Y\|^{1-\alpha}
                                                                    \tag{3}
$$
对全部充分小 $s$ 一致成立，因而 $g$ 也满足此式。常数 $K$ 只计几何，可取 $K\ge1$。则存在唯一的 $\mathfrak j$ 不动向量 $v_l(C)$ 满足
$$
       \boxed{\quad
         v_l(C)=\lim_{s\downarrow0} E_l J G_s,\qquad
         \|v_l(C)\|\le C_{l,\alpha} K .
                   \quad}                                          \tag{4}
$$
极限与切口无关，在几何固定、(2) 一致时跨全部这些场一致。不同 $l$ 的结果按正交投影兼容。

对任一 $\mathfrak j$ 实、垂直真空的单位向量 $\xi\in E_l$，取 $L>l/\alpha$。对 $R\ge2$ 令 $Y_R$ 如[远端低能表 (3)](filter.md#远端低能表)，使
$$
      E_L J'Y_R=\xi,\qquad
      \|J'Y_R-\xi\|\le C_L R^{l-L},\qquad
      \|Y_R\|+\operatorname{Lip}_{\rm dil}(Y_R)\le C_L R^l .         \tag{5}
$$
这里可额外要求关于同心伸缩共轭的算子范数 Lipschitz 界。确实选 $w\ge0$ 为支在 $(0,1)$ 的光滑概率密度，记 $a(D_{\rm p})=\int w(u)e^{-uD_{\rm p}}\,du$。用原构造先做 $a(D_{\rm p})^{-1}\xi$，范数至多 $e^l$，再按 $w$ 对向外伸缩的共轭求平均。平均先用弱积分，平移核的 $L^1$ 差即给算子范数 Lipschitz 界。由 $J'$ 对向外伸缩的热演化，(5) 成立，且 $Y_R$ 仍在半径 $R$ 的盘外。若需同心伸缩与指定初盘共心，将坐标原点先固定在初盘中心。

对任意两枚相邻试验，(3) 给
$$
          |g_s(Y_R)-g_s(Y_{2R})|
             \le C_L K R^{l-\alpha L}.                             \tag{6}
$$
对 $2^k R$ 求和。固定 $s$ 时 $\|J G_s\|<\infty$，故最远一项收敛到 $\langle\xi,J G_s\rangle$，无须这个范数一致。于是
$$
 \begin{aligned}
 \left|\langle \xi,J G_s\rangle-g_s(Y_R)\right|
    &\le C_{L,l,\alpha}K R^{l-\alpha L},\\
 \left|\langle \xi,J G_s\rangle-g(Y_R)\right|
    &\le C_{L,l,\alpha}\big(K R^{l-\alpha L}
                                    +\sqrt{\eta_s}+\eta_s R^l\big).
                                                                    \tag{7}
 \end{aligned}
$$
先固定 $R$ 送 $s$ 到零，再送 $R$ 到无穷，正给 (4) 的一致 Cauchy 性。$J G_s$ 及其带投影均为 $\mathfrak j$ 不动且垂直真空，只取这些 $\xi$ 就够。第一式取 $R=2$ 即得范数界。特别
$$
       \big|\langle\xi,v_l(C)\rangle-g(Y_R)\big|
                          \le C_{L,l,\alpha} K R^{l-\alpha L}.       \tag{8}
$$
不同切口可选相同试验，$g$ 不变，故极限相同。若 $0<\eta_s\le1$，还可取 $R=2\eta_s^{-1/(2(1+l))}$，$\alpha L\ge 2l+1$，得 (4) 的误差为 $O_{l,\alpha}(K\sqrt{\eta_s})$。$\eta_s=0$ 时直接送 $R$ 到无穷。

## 两次短管改动可在各固定带上求和

取[回路的二进差 (2)](short.md#两次正离开口)，$C_h$ 为其中两项正离条件信息之一。初盘半径固定、中心固定在零点，所有试验可先作共用伸缩使其落在单位盘紧内。半径比在固定紧区间。对任意 $\epsilon>0$，
$$
              \boxed{\qquad
                   \|v_l(C_h)\|\le C_{l,\epsilon} h^{3/2-\epsilon}.
                     \qquad}                                       \tag{9}
$$
由[短管的补片响应 (4)](short.md#补片试验的二进差)的证明，单项对 (5) 里的试验有
$$
             |g(Y_R)|\le C_L R^l h^{3/2}\sqrt{\log(e/h)} .
$$
其中常数关于两份范数的一次齐次性来自先对 $Y_R/(C_L R^l)$ 用[同心夹逼](effect.md#在同心盘之间只付宽度)。按[远端模估计](../selection/remote.md)，(3) 有固定 $\alpha$ 及 $K\le C h^{-b}$，只须某个有限 $b$。在 (8) 中先取 $R=2 h^{-\tau}$，$\tau>0,\ \tau l<\epsilon/2$，再取固定 $L$ 使 $\tau(\alpha L-l)>b+2$。这就证明 (9)。

因此以同一初盘做[一份共同有号试验 (2)–(4)](../selection/turn.md#一份共同的有号试验)，从固定表 $F_0$ 开始，每档加入两项 $C_h$ 各乘 $-2\pi/h$，所有普通项取 $E_l JG$，条件项取 (4)。$F_0$ 中两项普通互信息含一份整外部，已由 (1) 处理。所得实向量级数按范数绝对收敛，$0<\epsilon<1/2$ 时从 $h$ 开始的尾为 $O_{l,\epsilon}(h^{1/2-\epsilon})$。这一份固定表的真空标量和为 $2m(P)$。本结论尚未将任意两场之间的实际增量识别为该响应，也未据真空的表间标量相等断言不同有号表有同一向量。

## 随不动场的低谱连续性

取不动场 $P_i\to P$，$l$ 不落在 $P$ 的径向谱上。在[共形径向带的识别 (1)](../copy/physical.md#结论)下，上述各固定形状的 (4) 以及级数的和都强连续。短管和环切口取[固定半径比](short.md#取消半径比平均)的几何，开缝的真空费用一致趋零。由 (7)、(9) 只须在每只固定缝宽证明 $E_l J G_s$ 的连续性。普通项的一阶向量由[跨场强收敛](score.md#跨场的强收敛)给出，固定几何的范数一致有界。由实闭包 $\| \Delta^{1/2}G\|=\|G\|$，故在 $|\log\Delta|>M_0$ 截断 $J$ 仅损失 $O(e^{-M_0/4})$。剩下用模的连续紧支函数和[同一群作用](family.md)，再用 $E_l$ 的带识别即可。
