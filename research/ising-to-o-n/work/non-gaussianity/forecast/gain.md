# 回归分量上完整四阶近场的幂次增益

**研究推导，待复核。** 采用[四阶漂移](drift.md#结论)的模型、取态、W、平稳化和连续极限。取有正纪录上升量的遍历分量，设 $D_R=\Delta_R/(X_R/R^3)$ 的对数漂移 $\lambda>0$。以下在几乎每份 $h_0>0$ 的样本上成立。先取格距极限，近场倍率在此之后变化。

## 结论

在任一固定内紧集，取光滑内支非负大窗 $a$。仍记 $G$ 为极限磁核，$p(r)=\int_{B_r} G,\ q(r)=r^3/p(r)$，$S$ 为完整四阶型，包含根表中逃向无穷远的部分。存在 $\sigma>0$ 使
$$
 \boxed{\qquad
    S(a,a;B_r(x),B_r(x))
                       \lesssim r^\sigma r^3 p(r)
                   \qquad(0<r\le r_0).
       \qquad}                                                       \tag{1}
$$
球心一致，允许全部小半径。所用 $\sigma$ 未作数值估计。若 $\lambda=0$，则[回归时的下界 (3)](drift.md#结论)已排除 (1)。

按[磁谱平均](projection.md#频率平均)的局部化记号，$h_j(x)=\chi(x)e_j(x)$，$\chi$ 光滑内支，$M_j=S(a,a;h_j,\bar h_j)\ge0$，$p_j=p((1+|j|)^{-1})$。有
$$
              \frac1{L^3}\sum_{|j|\le L}\frac{M_j}{p_j}
                            \lesssim L^{-\sigma}.                   \tag{2}
$$
同一空间中的正算子，核为 $\chi(u)S(a,a;du,dv)\chi(v)$，对某个 $\epsilon>0$ 有单频及奇异值界
$$
     M_j\lesssim (1+|j|)^{-\epsilon},\qquad s_n\lesssim n^{-\epsilon}.        \tag{3}
$$
第二式的指数允许比第一式更小。这里和下文 $\chi$ 取实值。允许在结论之间缩小 $\sigma$。

## 小尺度费用

固定径向光滑函数 $\psi$，$\mathbf1_{B_1}\le\psi\le\mathbf1_{B_2}$。置
$$
             b_{x,r}=\frac{\psi((\,\cdot-x)/r)}{p(r)} .
$$
按[两次横向报告 (7)](four.md#一条光滑大窗)及[漂移 (1)](drift.md#结论)，在固定内紧集有
$$
 \begin{aligned}
     \|G b_{x,r}\|_\infty&\lesssim1,\qquad
       G b_{x,r}\gtrsim1\quad\text{于 }B_{r/2}(x),\\
     S(a,a;b_{x,r},b_{x,r})&\lesssim q(r),\qquad
                  d(b_{x,r})\lesssim q(r)r^{\lambda+o(1)} .          \tag{4}
 \end{aligned}
$$
说明这里不要求 $r$ 本身是回归半径。对任意二进 $r=2^k$，格点盒方差和[缩回一座内盒](drift.md#缩回一座内盒)给
$d(Q_r)\asymp D(k) r^3p(r)^3$。只须普通盒积分与球积分的固定倍率比较，径向递减和球体积即给这一点，$G$ 在球界上与球平均的可比性不需要。势在 $B_{r/2}$ 上的下界只取以观察点为中心的半径 $r/2$ 球。任意半径的末式用上一级或再上一级二进盒的未归一化亏损上控，$p(2r)\le8p(r)$，$q(2r)\le8q(r)$。

## 只在最小的一胞放一根横色

写 $\gamma=\min(\lambda,1)$，$\delta=\gamma/256$。对
$$
               4s\le t\le s^{1-\delta},\quad
                 b=b_{x,s},\qquad c=b_{x,t}
$$
有
$$
       \boxed{\quad
          S(a,a;b,b)\le C S(a,a;b,c)+C q(s)s^\delta .
             \quad}                                                 \tag{5}
$$
这里 $C$ 只依赖固定数据。由于 $Gc$ 在 $b$ 支撑上有固定正底，可取小的固定 $\alpha>0$，在第一根横色放真实报告
$$
        v=\frac{\alpha b}{G c-\alpha G b},
             \qquad T=(I+vG)^{-1}.
$$
在支撑外令 $v=0$。恰有 $T c=c-\alpha b$。而 $|Ta-a|\lesssim b$，因 $v\lesssim\alpha b$，在模受 $b$ 控制的列上可用几何级数。按[同一报告的三比一符号](pump.md#同一报告的次序)，用时间色及这根横色的列
$$
              X=a(1,-1),\qquad n=(b,0),\qquad m=(c,c),
                    \qquad E=X+L n,\quad F=m,\quad
                       L=s^{-\gamma/16}.
$$
它们逐点在闭未来锥。在报告的逆式中，$E$ 变成 $X+Z+Ln$，$Z=(0,a-Ta)$，$F$ 变成 $F'=(c,c-\alpha b)$。三份第一列与一份第二列的负四阶累积量非负。按[只读一根零方向分量](contact.md#只读一根零方向分量)，三份 $X$ 的项为零，两份 $X$ 中所求的项是
$$
                      6L S(a,a;b,2c-\alpha b).
$$

逐项核清余项。由 (4) 及 $p(t)/p(s),q(t)/q(s)\le(t/s)^3$，有
$$
 \begin{aligned}
    M&=S(a,a;b+c,b+c)\lesssim q(s)s^{-3\delta},\\
    D&=d(b+c)\lesssim (t/s)^{12}d(b_{x,2t})
                          \lesssim q(s)s^{\gamma/2}.
 \end{aligned}
$$
第二行用 $b+c\lesssim(t/s)^3 b_{x,2t}$，$t\le s^{1-\delta}$，以及 (4) 中充分小半径时 $\lambda+o(1)\ge3\gamma/4$。有两份 $X$ 另配 $Z,F'$ 的项为 $O(M)$。有一份及零份 $X$ 的项分别为 $O(L^2\sqrt{M D})$ 和 $O(L^3D)$，由两对的 Cauchy，先将有号局部窗按 $b+c$ 支配。除以 $L$，三种误差均为 $O(q(s)s^\delta)$。这就给出 (5)。这里每次都只用一份精度已固定的报告，无须对格距要求随 $s$ 变化的精度。

## 平移平均后沿半径比较

取非负光滑内支 $\zeta$，在待研究的内紧集的一座邻域为一。写
$$
       M(s)=\frac{1}{q(s)}\int \zeta(x)
                                S(a,a;b_{x,s},b_{x,s})\,dx .
$$
则 $0\le M(s)\le C$。对 $s\le u\le s^{1-\delta}$，有
$$
                     M(s)\le C M(u)+C s^\delta .                    \tag{6}
$$
令 $\mu(dy,dz)=S(a,a;dy,dz)$，是正测度。对所用稍大的内紧集上的近对，按[球覆盖](contact.md#平移和转动平均)有
$$
               \mu\{|y-z|\le 4t\}\lesssim p(t).
$$
当 $u\ge 32s$ 时，取 $t=u/8$。在 (5) 右边作平均，除以 $q(s)$。交换积分后，只用到 $|y-z|\le4t$ 的点对。每一对的系数至多
$$
                     C\big(\zeta(y)+O(t)\big)/p(t),
$$
因为中心 $x$ 限在 $B_{2s}(y)$ 内。另一方面 $M(8t)$ 中该对的系数至少
$c(\zeta(y)-C t)/p(8t)$，只取 $x\in B_{2t}(y)$ 即可。由于 $p(8t)\lesssim p(t)$，两处 $O(t)$ 在积分后同样只付 $O(t)$。这证明所需比较。若 $u<32s$，可用半径 $u$ 的有限个平移球覆盖 $B_{2s}$，每份 $b_{x,s}$ 受相应平移的 $b_{x,u}$ 之和乘常数上控。用正测度和半正定性先将交叉项归到自配，再将 $\zeta$ 平移回去。由 (4) 误差 $O(u)$，仍得 (6)。

## 在许多可回归处择一

断言存在 $\tau>0$ 使 $M(s)=O(s^\tau)$。由 (6) 只需看 $M_j^*=M(2^{-j})$。否则存在 $n\to\infty$ 使 $M_n^*\ge 2^{-o(n)}$。在整数段
$$
          (1-\delta/2)n\le k\le n,\qquad
                  U_k=\max_{k\le j\le n}M_j^*
$$
上，(6) 给 $M_k^*\le U_k\lesssim M_k^*$，因为所有 $j\ge k$ 的误差相对于 $U_k\ge M_n^*$ 一致趋零。$U_k$ 不增且一致有界，因此 $\log U_k$ 的总变差是 $o(n)$。对任意固定 $J$，除去 $o_J(n)$ 个 $k$，均有 $k-J,k+J$ 落在这段中且
$$
                         U_{k-J}\le 2U_{k+J}.
$$

取[平稳样本](drift.md#先对真实尺度平移)时可要求对每个包含自身的开邻域，负方向的回访指标有正下密度，且在上述固定比例段也有正的相对下密度。用紧度量空间的可数基、样本属于分量支撑以及对基开集的遍历定理即可，后一点将前缀计数相减。故可在反例列上进一步取 $k\to\infty$，使位移 $-k$ 返回原样本，$h_{-k}\ge h_0/2$，而对每个固定整数 $i$，
$$
          M^*_{k+i}\le C M_k^*,\qquad M_k^*\ge2^{-o(k)} .           \tag{7}
$$
常数 $C$ 与 $i$ 无关。具体可先给定有限邻域要求和 $J$，再让 $n$ 充分大，最后才把要求逐次增加。

## 以所选质量作单位

写 $r=2^{-k}$，$m=M(r)$。用差变量定义
$$
           \nu_r(\varphi)=\frac1{m p(r)}
              \int \zeta(y)\varphi((z-y)/r)\,\mu(dy,dz).
$$
取 $L>0$，选二次幂 $u\in[2Lr,4Lr)$。由 $M(u)$ 的中心积分，得
$$
        \nu_r(B_L)\lesssim
            \frac{p(u)M(u)}{p(r)m}+O_L(r/m).
$$
确实 $|z-y|\le Lr$ 时可在 $B_{u/2}(y)$ 读两份 $b_{x,u}$ 的正底。换权的 $O(u)$ 仍用近对质量上界。按 (7)，$G_r=q(r)G(r\,\cdot)$ 的回归和 $r/m\to0$，取子列使 $\nu_r$ 在紧支连续测试上趋于 $\nu$。对所有 $L>0$，
$$
              \nu(B_L)\lesssim\int_{B_L} G_*(v)\,dv ,
                   \qquad G_*=\lim_r G_r .
$$
常数一致，因为 $p(u)/p(r)$ 是 $G_r$ 的球积分，半径只需放大固定倍数。$G_*$ 是 $G$ 的固定正常数倍。

对固定紧支窗 $f$，令 $[f]_{x,r}=f((\,\cdot-x)/r)/p(r)$。对连续紧支 $f,h$ 由换元得
$$
 \frac1{q(r)m}\int\zeta(x) S(a,a;[f]_{x,r},[h]_{x,r})\,dx
               \longrightarrow
                       \int d\nu(z)\int f(v)h(v+z)\,dv .            \tag{8}
$$
与[未除 $m$ 的换元](contact.md#平移和转动平均)相比，换权误差为 $O_{f,h}(r/m)$。取 $f=h=\psi$，左边等于一，故 $\nu\ne0$。

沿用[三壳的两列](shell.md#从薄壳到分立矩阵)，先保持光滑厚度。对 $G_*$ 记报告逆式为 $P$，两份闭未来输入是 $n_1,n_2$，$\ell=(1,1,0)$。说明 (8) 右边在
$$
                       f=\ell P n_1,\qquad h=\ell P n_2
$$
上非负。在中心 $x$ 处将报告精度按 $1/p(r)$ 缩放，使用[同一份报告的局部逆式](contact.md#局部单位及报告)。对 $E=X+t[n_1]_{x,r}$、$F=[n_2]_{x,r}$，$X=a(1,-1,0)$，两份局部输入变成 $[P_r n_i]_{x,r}$，$P_r n_i\to P n_i$ 一致。$X$ 另加一份固定倍局部窗上控的列。取 $t=r^{-\gamma/16}$，读三比一式，除以 $6t q(r)m$。与 (5) 的展开相同，局部支撑半径只需 $C r$，$M=O(q(r))$，$D=O(q(r)r^{\gamma/2})$。故所有误差除后为 $O(r^\delta/m)=o(1)$。

从 $P_r n_i$ 换到 $P n_i$ 时不要求收敛有幂。事实上两枚局部列支在固定倍球，先作中心积分，按 (7) 用覆盖它们的二进上一级窗估计。因 $\mu$ 为正测度，除以 $q(r)m$ 后上述替换只付一致误差乘固定常数。于是 (8) 右边的非负性成立。

$\nu$ 的空间转动平均仍非零，并且满足[径向差核的三壳检验](shell.md#设定与结论)。由 $G_*$ 的双向增长指数 $\beta>1$，该引理要求转动平均为零，矛盾。故 $M(s)\lesssim s^\tau$。

## 去平均与谱的推论

函数 $x\mapsto S(a,a;b_{x,r},b_{x,r})/q(r)$ 一致 Lipschitz。按[去掉球心平均](contact.md#平移和转动平均)将格差移给光滑的 $a$，用 (4) 于每个固定光滑大包络。故在 $\zeta$ 为一的内紧集上，若函数某处取值 $v$，它对 $\zeta$ 的积分至少为 $c v^4$。得 (1)，可取 $\sigma=\tau/4$。

由[折回磁谱](projection.md#折回磁谱)，用一个足够小支撑使单位频率球内 Fourier 变换模有正底的 $\psi$ 代替原窗，(1) 给
$$
                    \sum_{|j|\le L} M_j
                             \lesssim L^{3-\sigma}p(1/L).
$$
右侧与 $L^3 p(1/L)$ 比较即为 (2)。这里不能从频率平均直接读出每个 $M_j$ 的幂次。

## 两个小胞各作一次补偿

对 (3)，先证单频界。可将 $a$ 换为另一非负光滑内支窗 $a_0$，在 $\chi,a$ 的支撑的一座邻域为一。确实对 $h_j$ 的实部或虚部 $h$，$S(h,h;\cdot,\cdot)$ 逐项非负，故代价只变固定倍。写
$$
     M(u,v)=S(u,v;a_0,a_0),\quad
     \phi_f=\frac{Gf}{Ga_0},\qquad m=1+|j| .
$$
取光滑非负的单位分解 $\eta_I$，覆盖 $\chi$ 的支撑，每份支在中心 $x_I$、半径 $r$ 的球中，中心按边长可比于 $r$ 的立方网选取。另取 $f_I$ 在 $B_{2r}(x_I)$ 为一，支在 $B_{3r}(x_I)$ 中，光滑、值在 $[0,1]$。所有这些窗的一阶导数为 $O(r^{-1})$。令 $\phi_I=\phi_{f_I}$，且
$$
        u_I=\frac{h\eta_I}{\phi_I},\qquad
        \Lambda_{IK}=
              \begin{cases}
                 1,& |x_I-x_K|\le 10r,\\
                 r^3G(|x_I-x_K|/2)/p(r),& |x_I-x_K|>10r .
              \end{cases}
$$
在 $B_r(x_I)$ 上有 $\phi_I\asymp p(r)$，$|\phi_K|\lesssim p(r)\Lambda_{IK}$。同时 $\sup_I\sum_K\Lambda_{IK}\lesssim p(r)^{-1}$，按径向递减作体积分即可。

取 $u,v\in\{u_I,u_K\}$，则对某个固定 $C_1$，
$$
 \begin{aligned}
   2S(u,v;f_I,f_K)
      ={}&M(\phi_I u,\phi_K v)+M(\phi_K u,\phi_I v)
                               +O(m^{-1/2}r^{-C_1}).                \tag{9}
 \end{aligned}
$$
用的是[一侧补偿 (6)](pump.md#消去两条横轴间的大项)及[内支主窗](frequency.md#两根或三根横色)。在
$A(u f_I;v f_K)+A(u f_K;v f_I)$ 的每项两边各作一次。为见误差一致，所有需代入振荡位置的列形如 $h w$，$w$ 的一致范数及一阶导数至多是 $1/r$ 的固定幂，由 $\phi_I$ 在对应支撑的下界即可。核的一阶导数局部可积，因为 $\rho<2$。一次分部积分得
$\|G(h w)\|_\infty\lesssim m^{-1}r^{-C_2}$。补偿时可先把每个窗按一致范数压到一，其余系数恢复只损 $1/r$ 的固定幂。由此得 (9)。

在 (9) 取 $u=v=u_I$，主项绝对值由 (1) 及正测度至多
$C\Lambda_{IK} r^{3+\sigma}p(r)$，取 $u=v=u_K$ 同样成立。$S(\cdot,\cdot;f_I,f_K)$ 半正定，故左端的 $u_I,u_K$ 混项也有同一界加相同误差。此时右边第二项的绝对值至多 $C\Lambda_{IK}^2 r^{3+\sigma}p(r)$，由 $M$ 的半正定性及 (1)。因为 $\Lambda_{IK}\lesssim1$，得到
$$
    |M(h\eta_I,h\eta_K)|
           \lesssim \Lambda_{IK} r^{3+\sigma}p(r)
                                    +m^{-1/2}r^{-C_1}.
$$
在全部 $I,K$ 上相加得 $M(h,h)\lesssim r^\sigma+m^{-1/2}r^{-C_1-6}$。取 $r=m^{-c}$，$c>0$ 固定充分小，即得单频幂增益。

最后 $S(a,a;h_j,\bar h_l)$ 的绝对值不超过 $\sqrt{M_jM_l}$。又对任意固定 $k$ 其至多 $C_k(1+|j-l|)^{-k}$，只须对全部光滑包络作[共同平移差分](frequency.md#总频率的衰减)。取两个界的几何平均，在 $|j|,|l|>L$ 的压缩上以行列和得算子范数 $O(L^{-c'})$，$c'>0$。其余矩阵秩 $O(L^3)$，这就给出 (3) 的后式。这里未取得每一频率相对于 $p_j$ 的幂增益。
