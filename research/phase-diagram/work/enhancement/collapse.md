# 一个正常端和一个任意弱端的同号合并

研究推导，待复核。取[真实两平面的普通历史 (H)](history.md#结论)，半径 $r$，记 $g=g_r,\ b=b_r,\ d=b/g$。在真实半径表的角图上，任意删弱外部，所用各盒子的充分大固定倍邻域未动。每一枚实际角腿带其半径。以下 $\operatorname{av}$ 是按原盒大小归一的平均，若指定核心点，只将非核心的项置零。用 $[i]$ 表普通角腿再除以[端因子](carrier.md#用同一个局部普通端单位) $l_i$，二荷 $2i$ 不除。不同固定比例的合格尺度可同时用一份 $l_i$，因它们与 $L_i$ 的差是负幂，按[普通端切线](carrier.md#用同一个局部普通端单位)的证明适用于空间平均。

## 结论

以 $C$ 表当前角词，$G$ 在本页表示当前普通二点，真实全格普通二点写 $G_0$。$X$ 是任意一枚弱外腿，$Y$ 是另一枚外腿，均可用非负窗。固定一座边长 $\theta r$ 的立方体 $B$，$\theta>0$ 为充分小的固定常数。记
$$
   A_i=G(Y,[i]),\quad F_{ij}=G([i],[j]),\quad
   M_{ij}=C([i]+[j]-X-Y),\quad H_i=C(2i-X-Y).
$$
假定在 $B$ 及其附近的一座半径为固定数倍 $r$ 的大盒中，核心点上
$$
                         c a\le A_i\le C a                          \tag{A}
$$
对某个 $a>0$，$c,C$ 固定。可允许预先删去额外的多项式稀疏单点。取任意满足[弱端权 (1)](carrier.md#结论)的 $\sigma_i\ge0$，在所用盒内 $R^{o(1)}$ 指 $r^{o(1)}$。则除去任意幂小的表概率，同时对当前图、$X,Y,\sigma$ 有
$$
     \boxed{\qquad
       \operatorname{av}_{i,j\in B}^{\rm 核心}
                   \sigma_i\, l_j M_{ij}
                   \ \lesssim\ d^{-1}
                          \operatorname{av}_{i\in B}^{\rm 核心} H_i .
        \qquad}                                                     \tag{1}
$$
$l_j$ 可换成一。右边没有扩大 $B$，常数不读两外端响应大小。关键是先将任意小盒平均有界的 $\sigma$，换成从此处真二荷端取得的非负权。单表上二荷权可以无界，也没有逐点正底。

## 核心行与局部二荷

核对本页对典型表的要求。在任意固定几何下，可先剔除多项式稀疏点使以下同时成立。

* 在每个核心行 $i$，对距它 $[\delta r,C r]$ 的 $j$，除至多 $r^{-c_1} r^3$ 个坏伙伴外，$F_{ij}\asymp G_0(i-j)$。这里 $\delta>0$ 可任意预先固定；比较中的数值因子可用 $1/2,2$，只须完整倍率预先足够大。全格用[普通好对](weight.md#结论)，下盖用[自由盒的双普通端](terminal.md#随机根闭迹与两种损失)中定标两端的证明。该证明的邻步误差、两小窗的相对下界不使用高斯性。若需下界在整个 $\delta$ 范围统一，按距离二进档用包含的固定相对大盒，取预给的固定多个平移几何即可。坏对可对称化。以下称好对时均限在所需的固定距离范围。
* 对任意上述 $\sigma$，$\sum_{j\in B}^{\rm 核心} F_{ij}\sigma_j\lesssim r^3 g$，在固定倍盒内也成立。用[端因子带权的行估计](carrier.md#保留带权行和)。特别 (A) 的背景下
$$
   K_i(j,k)=C(i+[k]-Y-[j])/G(i,Y)
         \lesssim F_{jk}+F_{ij} A_k/A_i .                          \tag{2}
$$
这是以 $Y-i$ 作背景的核，行端为 $j$，列端为 $k$，整体共轭不变。对所有这样的核使用[有向反平均值](../../../ising-to-o-n/work/non-gaussianity/schur/report.md#结论)，包含非负窗背景及给定表的 XY 情形。特别若在集合 $E$ 上 $K_i(j,v)\ge m_0>0$，且
$\operatorname{av}_{k\in E}\omega_k K_i(j,k)\le C_0$，则
$$
        K_i(w,v)\ \gtrsim\ \frac{m_0}{C_0}
                         \operatorname{av}_{j\in E}\omega_j K_i(w,j).
                                                                    \tag{3}
$$
只须把速率取为 $\omega_j/K_i(j,v)$，可统一用原胞分母。转置核相同。$[j]$ 可作任意正伸缩，因在中间标签两份同乘一因子，速率可调整。

在距 $B$ 为 $r$ 量级处取两座互离、边长 $\asymp r$ 的格胞，记合在一起的普通均匀窗为 $S$。取只含较大固定邻域的自由角图，用它定义
$$
                 p_i=C_{\rm free}(2i-S-S)/(b g).
$$
有 $p_i\le r^{o(1)}$，$p_i$ 在小盒的平均有统一上界，且在 $B$ 内所有给定固定比例的宏观子盒其平均有正底。上界用[四点正矩](quartet.md#结论)和[两普通端接近](flank.md#给定表的窗口)的无高斯版本。下界只计两普通端各在一只不同的格胞。真全格由[全部三点下界](azimuth.md#结论)取得，删到充分大完整盒的空间平均损失可任意小。确实[一条标记链的出盒损失](margin.md#整表平均的保留路)只用普通触面及[近链相对高矩](mass.md#结论)，两者在 (H) 可用，未使用磁高斯。为使下界对指定小格同时成立，可先只用大盒内的标记位置平均和上述出盒估计，选大完整倍率后得到；也可平移保留盒使每个指定标记位置都达到真平均的正比例。最后按[删到固定盒的角词偏差](margin.md#给定真表的上界)取得单表结论。原图在任一阶段都支配这张固定自由小盒。

取固定小门槛 $c_2>0$，只在核心点且 $p_i\ge c_2$ 时保留此权，记 $q_i$，其余置零。于是所用固定小盒均值上界及宏观子盒的平均正底都还成立。可在 $S$ 上另外删去任一多项式稀疏点集，仅使 $p_i$ 的读数在任意 $i$ 上降低 $o(1)$，由四点正矩的逐点高概率上盖。以下各步只用有限个固定相对尺度，$\theta$ 及其内的小格比例先定，最后取完整倍数和 $c_2$。


## 用本地一访合并一枚好对

固定 $i$ 使 $q_i>0$。称 $i,j$ 分离良好，若二者在 $B$ 内为核心点、相距至少 $\delta r$ 且为好对，$0<\delta\ll\theta$ 稍后固定。在 $S$ 中删去全部非核心点及与 $j$ 不好的点，称剩下的窗为 $S'$，使用原密度。由[一访的弱腿下界](../../../ising-to-o-n/work/non-gaussianity/onset/fuse.md#两个方向)，
$$
 \begin{aligned}
      \operatorname{av}_{k\in S'} l_k K_i(k,i)
       &=\frac{C(2i-Y-S')}{l_i G(i,Y)}\\
       &\gtrsim\frac{C(2i-S'-S')}{l_i G(i,S')}
                              \gtrsim b q_i/l_i^2 .                 \tag{4}
 \end{aligned}
$$
上式在 $S'$ 用原 $S$ 的归一，末步以普通行和 $G(i,S')\lesssim g l_i$ 及 $q_i$ 的自由盒下界。对 $k\in S'$，用四标签三角给
$$
          K_i(j,k)\ge
           \left(\sqrt{F_{ij}A_k/A_i}-\sqrt{F_{jk}}\right)^2
                            \gtrsim g .
$$
确实 $F_{ij}\gtrsim g/\theta$，用[轴值预测](mirror.md#放大固定倍数)与 $G_0$ 一范下界，而 $F_{jk}\lesssim g$。这里先依 (A) 常数取小 $\theta$，再取 $\delta$。在 $S'$ 中 $\operatorname{av}_a l_a K_i(a,k)\lesssim g$，按 (2) 及普通行和。于是在转置核中以 $j$ 为终点作 (3)，用 (4) 得
$$
                           K_i(j,i)\gtrsim b q_i/l_i^2 .            \tag{5}
$$
在原核上限制 $j$ 与 $i$ 分离良好。由 $F_{ij}\lesssim_\delta g$，按 (2) 有普通行和上界。将 $w=X,v=i$ 代入 (3)，用 (5) 及
$K_i(X,j)=M_{ij}/A_i,\ K_i(X,i)=H_i/(l_i^2 A_i)$，得到
$$
         q_i\operatorname{av}_{j:\ \text{分离良好}} M_{ij}
                                 \lesssim H_i/d .                   \tag{6}
$$
若 $q_i=0$ 也成立。这里未用 $X$ 的响应下界。

## 把其它权换成一访权

先对任意同在 $B$ 的核心 $i,j$，在 $B$ 内取与二者均距至少 $4\delta r$ 且都好的核心伙伴 $w$，其数目不少于 $c |B|$。由四标签三角
$$
                M_{ij} A_w\le 2 M_{iw} A_j+2 M_{jw} A_i .
$$
按 (A) 及两原位置权的有界平均，(1) 的左端因而至多常数倍下列量之和，
$$
        \operatorname{av}_{j\in B}\operatorname{av}_{i\in E_j}
                             \omega_i M_{ji},\qquad
 E_j=\{i\text{ 核心}: |i-j|\ge4\delta r,\ i,j\text{ 好}\}.
$$
$j$ 只取核心，$\omega=\sigma,l$ 或一，$E_j$ 仍用 $|B|$ 作分母。

固定 $j$，在 $K_j$ 上取终窗
$$
           v=\frac1{|B|}\sum_{k:\ j,k\ \text{分离良好}} q_k[k].
$$
则 $K_j(i,v)\gtrsim g$ 对所有 $i\in E_j$ 成立。确实在 $i$ 附近 $B$ 内取一只边长 $\delta' r$ 的格胞，距 $i$ 为 $[2\delta' r,10\delta' r]$，$\delta'\ll\delta$。即使在边角也可沿内向放置。该胞去掉与 $i$ 或 $j$ 不好的点后，$q$ 的归一总量仍有正底，按前述宏观子盒下界和 $q_k\le r^{o(1)}$。对这些 $k$，$F_{ik}\gtrsim g/\delta'$，$F_{ij}\lesssim_\delta g$。用四标签三角的另一项占优，
$$
       K_j(i,k)\ge
           \left(\sqrt{F_{ik}}-\sqrt{F_{ij}A_k/A_j}\right)^2
                              \gtrsim g
$$
于 $\delta'$ 足够小时成立。对这一步所用的子盒只要一份更细的固定网格即可。另一方面，由 (2) 及带权行和，$\operatorname{av}_{k\in E_j}\omega_k K_j(i,k)\lesssim g$。故 (3) 给
$$
       \operatorname{av}_{i\in E_j}\omega_i M_{ji}
              \lesssim \operatorname{av}_{k:\ j,k\ \text{分离良好}}
                                      q_k M_{jk}.
$$
对 $j$ 平均，右侧交换次序用 (6) 即得 (1)。整个证明均在有实际响应的当前图做，$Y$ 在两个因子中重复时用它作公共背景，每个关联因子内对该窗作线性延拓。
