# 梯度长度选权的非线性散度像稠密

**研究推导，待复核。** 补足[自适应投影判据最后一节](adaptive.md#所需的实际测试)里的非线性像逼近。使用[可见算子提升](design.md#线性解的存在)的球面及混合转动。以下只在固定有限图上用紧流形 Sobolev 不等式和线性平方和算子的 Poincaré 不等式，不需要随图一致的正则性常数。

## 结论

固定隐轴数 $d\ge2$ 及至少一根可见轴。记可见投影为 $z_i$，全体可见投影的边缘为 $\mu$，给出投影后的一根隐轴二点为 $K_{ij}$。取任意固定 $\epsilon>0$。对可见光滑函数 $\psi$ 置
$$
      a_i=(\epsilon^2+|\nabla_i\psi|^2)^{1/2},
      \qquad w_i=\nabla_i\psi/a_i,\qquad m_i=\sum_j K_{ij}a_j.
$$
令 $R_\epsilon(\psi)$ 为[变权公式 (1)](adaptive.md#变权的平方式)的一次分部，亦即
$$
         \mu[F R_\epsilon(\psi)]
                 =\mu\sum_i m_i w_i\cdot\nabla_i F.
$$
则
$$
 \boxed{\quad
      \overline{\{R_\epsilon(\psi):\psi\text{ 可见光滑}\}}^{\,L^2(\mu)}
                      = L^2_0(\mu).
     \quad}                                                        \tag{1}
$$
这里取的是像本身的闭包。特别给定 $F\in L^2(\mu)$，能在任意预定 $\epsilon\downarrow0$ 上选择光滑 $\psi_\epsilon$，使 $R_\epsilon(\psi_\epsilon)\to F-\mu F$。由此，[散度余项的四点差上界](rectangle.md#在实际投影中计入其余正项)只需在这样一列上控制。尚未证明所需的二阶估计。

## 升到球面再作线性椭圆正则化

记 $\mathcal M$ 为原单位球面直积，$\sigma$ 为独立球面概率。可见边缘密度相对独立球面投影为 $p(z)$，它在闭球直积上光滑且严格正。写 $r_i=(1-|z_i|^2)^{1/2}$。取各点所有可见轴与隐轴之间的转动生成元
$$
          D_{i\alpha\gamma}=s_{i\gamma}\partial_{z_{i\alpha}}
                              - z_{i\alpha}\partial_{s_{i\gamma}},
$$
$\alpha$ 可见，$\gamma$ 隐，$D_i$ 表本点全组，$D$ 为全体。记 $\nabla,\Delta$ 为整个球面直积的梯度、Laplace 算子。$D$ 的各分量为无散度 Killing 场。由[混合转动及其交换子的谱隙](design.md#线性解的存在)，
$$
               \|u-\sigma u\|_2\le C\|D u\|_2 .
$$

令 $G_{ij}=K_{ij}/(r_ir_j)$，$G_{ii}=1/d$。在 $i\ne j$ 处 $G_{ij}=r_i r_j c_{ij}(z)$，$c_{ij}$ 光滑、非负，由球面幂级数即知。$G$ 逐项非负且一致正定，因为隐角图密度相对独立角律有固定正下界。取任意实阵列 $q=(q_i)$，每个 $q_i$ 与 $D_i$ 同维，令
$$
         A_i=(\epsilon^2 r_i^2+|q_i|^2)^{1/2},\qquad
      \mathcal E(s,q)=\tfrac12 p(z)\sum_{ij}G_{ij} A_i A_j ,
             \qquad B=\partial_q\mathcal E .
$$
对 $q=D\psi$ 且 $\psi$ 可见，有 $|D_i\psi|^2=r_i^2|\nabla_i\psi|^2$，故 $A_i=r_i a_i$。于是
$$
      D^* B(s,D\psi)=p R_\epsilon(\psi)                            \tag{2}
$$
在可见测试上成立，也在全体光滑测试上成立，后者先对每点隐轴正交群平均即可。伴随按 $\sigma$ 取。

先取光滑可见 $f$，$\mu f=0$，令 $g=p f$。给 $\delta>0$，将求解
$$
             -\delta\Delta\psi+D^*B(s,D\psi)=g,\qquad \sigma\psi=0.
                                                                    \tag{3}
$$
所需的是对固定 $\delta$ 有 $\psi\in H^2$ 和 $|\nabla\psi|$ 有界，且
$\delta\|\Delta\psi\|_2\le C\sqrt\delta$，后一个常数不读 $\delta$。

## 两次光滑化

先在 $A_i$ 及 $G_{ij}=r_i r_j c_{ij}$ 的显式半径处都把 $r_i$ 换为 $(r_i^2+\eta)^{1/2}$，$\eta>0$ 充分小，对角 $G_{ii}$ 不动。矩阵仍逐项非负且一致正定。记通量为 $B_\eta$。一致地有
$$
 \begin{aligned}
     &B_\eta(s,0)=0,\qquad
       cI\preceq\partial_q B_\eta\preceq C_\epsilon(1+|q|)I,\\
     &|B_\eta(s,q)|+|\nabla_s B_\eta(s,q)|\le C_\epsilon(1+|q|).
 \end{aligned}                                                      \tag{4}
$$
下界将 $G$ 写成 $cI$ 加一份半正定且逐项非负的余项。余项与 $A$ 的复合仍凸，因在非负象限逐坐标不减。其余界限中同点项是线性的。异点项含
$r_i r_j c_{ij} A_j q_i/A_i$，此处使用换后的半径。$|\nabla_s r_i|\le1$，而 $q_i/A_i$ 的一次微分在乘上 $r_i$ 后一致有界。$\nabla_s$ 在此只对基点求导，没有微分 $q$。

再取 $0<\rho\le1$，置 $v+\rho B_\eta(s,v)=q$，令 $B_{\eta,\rho}(s,q)=B_\eta(s,v)$。这是用
$\inf_v(\mathcal E_\eta(s,v)+|q-v|^2/(2\rho))$ 替换原能量。$\partial_q B_{\eta,\rho}$ 的本征值由原来的 $b$ 换成 $b/(1+\rho b)$，又
$$
         \nabla_s B_{\eta,\rho}
              =(I+\rho\partial_q B_\eta)^{-1}\nabla_s B_\eta(s,v),
                 \qquad |v|\le |q| ,
$$
其中矩阵在 $v$ 处求值。故 (4) 仍成立，下界可略减，且另有 $\partial_q B_{\eta,\rho}\preceq\rho^{-1}I$。

对这个通量解 (3)，暂记解为 $u$。直接在零均值 $H^1$ 上极小化加上 $\delta|\nabla u|^2/2-g u$ 的能量积分。严格凸性给唯一性，按每点隐轴独立转动不变，故 $u$ 可见。由方程测 $u$ 自身及 $D$ 的 Poincaré 式，
$$
             \|u\|_2^2+\|D u\|_2^2+\delta\|\nabla u\|_2^2\le C_g . \tag{5}
$$
常数不读 $\eta,\rho,\delta$。固定三项参数时 $u\in H^2$。为说明所需的这一标准步骤，在每个坐标片上通量关于坐标梯度一致椭圆且 Lipschitz，其显式坐标导数至多为梯度的一次增长，常数可读三项参数。对弱方程取坐标差商，测以相同差商的 $u$ 乘内部截断平方。梯度差商的二次项用椭圆性下估，坐标差商项及截断导数用 Cauchy 吸收一半，再付 $C(1+\|u\|_{H^1}^2)$。右端 $g$ 光滑。故内部梯度差商二阶有界，有限覆盖即可。

## 与转动交换的测试

以下简写 $B_*=B_{\eta,\rho}(s,Du)$。先把 (3) 乘 $-\Delta u$ 积分。因每个 $D_\alpha$ 与 $\Delta$ 交换，
$$
 \int D^*B_*\,(-\Delta u)
                =\int\sum_\alpha \nabla B_{*,\alpha}
                                           \cdot\nabla (D_\alpha u).
$$
各积分均用 $\sigma$，此处 $\alpha$ 遍历全组。右端由 (4) 至少为
$c\|\nabla D u\|_2^2-C(1+\|Du\|_2^2)$，左边方程右端移两次导数得 $\int(-\Delta g)u$。故
$$
                 \delta\|\Delta u\|_2^2+\|\nabla Du\|_2^2\le C_g .   \tag{6}
$$

另需固定 $\delta$ 的梯度一致上界。取 $q\ge0$ 为实指数，$U=(1+|\nabla u|^2)^{1/2}$，$\theta=\min(U,M)^q$，$M>1$，改测
$L_\theta u=-\operatorname{div}(\theta\nabla u)$。令
$$
      J=\theta I+
        q\,\mathbf1_{\{U<M\}} U^{q-2}\nabla u\otimes\nabla u .
$$
由等距变换下 $u\mapsto L_\theta u$ 的等变性，沿每个转动的微分恰为
$D_\alpha L_\theta u=-\operatorname{div}(J\nabla D_\alpha u)$。所以
$$
   \int D^*B_* L_\theta u
          =\int\sum_\alpha \nabla B_{*,\alpha}\cdot J\nabla D_\alpha u
          \ge -C(q+1)\int\theta U^2 .
$$
最后一步用 (4) 对基点的导数界及 $\theta I\preceq J\preceq(q+1)\theta I$，在 $J$ 内积用 Cauchy 吸收一半。固定参数时 $B_*\in H^1$，上述两个交换等式在 $H^2$ 上可以先用光滑截断和光滑 $u$ 再逼近，或在转动的差商下直接取 $H^{-1}$ 极限。在截断分界，$U$ 的弱导数几乎处处为零。

通常的 Laplace 项由 Bochner 分部给
$$
     \int(-\Delta u)L_\theta u
        =\int\theta\big(|\nabla^2 u|^2+
                    \operatorname{Ric}(\nabla u,\nabla u)\big)
                   +\tfrac12\int\nabla\theta\cdot\nabla|\nabla u|^2
        \ge\int\theta|\nabla^2u|^2 .
$$
右端 $\int g L_\theta u=\int\theta\nabla g\cdot\nabla u$。故只要 $U^{q+2}$ 可积，送 $M\to\infty$ 有
$$
           \int U^q|\nabla^2 u|^2\le C_{\delta,g}(1+q)\int U^{q+2}.
$$
对 $U^{p/2}$ 用紧流形 Sobolev 不等式及 $|\nabla U|\le|\nabla^2u|$，$p=q+2$，可先截断。有某固定 $\chi>1$ 使
$$
                \|U\|_{p\chi}\le
                     (C_{\delta,g}p^3)^{1/p}\|U\|_p .
$$
由 (5) 从 $p=2$ 起迭代得 $\|U\|_\infty\le C_{\delta,g}$，不读两项光滑参数。

## 回到原通量

固定 $\delta$，送 $\eta,\rho\downarrow0$。由 (5)–(6) 取弱 $H^2$、强 $H^1$ 收敛子列，梯度仍有界。通量在每个 $r_i>0$ 的内部点局部一致收敛，结合 (4) 得到 (3) 的弱方程和 (6) 的界。极限 $\psi$ 可见。在每点球面上取正交群的光滑近单位卷积，再对各点隐轴正交群平均，得到可见光滑 $\psi_j\to\psi$ 于 $H^2$，且 $\sup_j\|\nabla\psi_j\|_\infty<\infty$。所用的球面光滑不变函数在可见闭球上光滑，见[线性提升的边界说明](design.md#线性解的存在)。

固定梯度上界以内，原通量在基点与 $q$ 上 Lipschitz，导数几乎处处于 $r_i>0$ 的区域按普通微分计算，界见 (4)。故
$B(s,D\psi_j)\to B(s,D\psi)$ 于 $H^1$，可先取梯度逐点收敛子列，再对乘以固定 $\nabla D\psi$ 的系数差用支配收敛，另一项用 $H^2$ 强收敛。由 (2)–(3)，
$$
       \lim_j\|p(R_\epsilon(\psi_j)-f)\|_{L^2(\sigma)}
                  =\delta\|\Delta\psi\|_2\le C_g\sqrt\delta .
$$
固定图上 $p$ 有一致正下界，令 $\delta\downarrow0$ 即可。光滑可见的中心化测试在 $L^2_0(\mu)$ 中稠密，证明 (1)。
