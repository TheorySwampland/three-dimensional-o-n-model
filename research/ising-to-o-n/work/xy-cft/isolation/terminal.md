# 用有限个整体伸缩消去匹配路径的终面

**条件引理，研究推导待复核。** 在[四维参数的 Stokes 公式](../exit/stokes.md#分块外微分)中，只处理 $\ell(Y(U,v_*))$ 及三个 $T_k$。把整个有限格表作一次平移平均，再同时伸缩格距、表域和锚点，取有限个倍率的有号组合，系数和为一。终面与[有限表插值余项](../exit/broad.md#插值与结论)的配对可以压到任意给定幂。只须提高远端真空投影截止，不需把位置多项式加权的插入添入表。这里先让测试只读真场，未处理与细表共用的噪声，也未处理路径中间各 $B_k$ 的外缘项。

## 加权配对

固定三维共形基场，取[任意粗高斯测试](../exit/broad.md)的 $m,\omega,F,R_F$。用 $\eta>0$ 严格小于那里的余量指数及最低奇层以上的间隔，还取它小于所有大于三的能量与三的最小间隔。每个有界谱带有限维。固定整数 $J\ge1$，选远端截止 $b\ge J+5$。以下 $B$ 可随 $b,J$ 及基场变化，与任意小的固定 $\vartheta>0$ 无关。记
$$
                       \mathcal A=C_\vartheta m^B\omega^{1-\vartheta}.
$$
固定有界支撑的指数窗可取 $m=\omega=1$。以下内积均在基场下，必要时先中心化。

设 $K$ 是单位球内、内部正交不变、中心化的普通读数，$p>2$，允许有空间取向。$K$ 的径向态在能量不超过三的投影为零。则在 $|y|\le C m$ 有一常数 $c(K)$，使对 $0<s\le1$，
$$
 \begin{split}
       \langle K_{s,y} R_F\rangle
                  &=s^3 c(K) n_{R_F}(y)
                                  +O(\mathcal A\|K\|_p s^{3+\eta}),\\
     n_F(y)&=\sum_{a,i}\varphi_a^i(y)
                      \langle\phi^i(y)\partial_a G(S)\rangle ,
               \qquad |c(K)|\le C_p\|K\|_p .
 \end{split}                                                       \tag{1}
$$
$n_{R_F}$ 按插值作同一线性组合。关键是 $c(K)$ 与 $s$ 无关。外区 $|y|>C m$ 另有
$$
       |\langle K_{s,y} R_F\rangle|
          \le \mathcal A \|K\|_p s^{3+\eta}|y|^{-b-3-\eta}.           \tag{2}
$$

为说明 (1)，用[逐壳展开](../exit/broad.md#点腿与近端积分)，取 $\eta_1>\eta$ 仍小于上述各间隔。最内球定为 $r_0=c_0s$，其外取 $r_j=2^j r_0$，直到固定小半径。最内球中用普通读数，其后各壳只须用径向态的高能估计。把窗换到 $y$ 并只留最低磁层，最内球贡献为 $s^3 c_*(K)n_{R_F}(y)$，第 $j$ 个外壳贡献为
$$
               r_j^3 c_j(K)n_{R_F}(y),\qquad
                      |c_j(K)|\le C_p \|K\|_p (s/r_j)^{3+\eta_1}.
$$
这里用以 $r_j$ 为单位的归一壳及半径 $s/r_j=(c_0 2^j)^{-1}$ 的读数，故每个 $c_j$ 都与 $s$ 无关。允许 $K$ 带空间取向，内部群不变仍使作用在最低磁层的矩阵为标量，窗的空间方向变化进入一次余项。各壳余量至多
$\mathcal A\|K\|_p(s/r_j)^{3+\eta_1}r_j^{3+\eta}$，最内球删去第一个比值，外部固定半径只用高能余量。求和后把系数补成
$$
                    c(K)=c_*(K)+\sum_{j\ge0}(c_0 2^j)^3 c_j(K).
$$
遗漏尾巴的绝对值至多 $C\|K\|_p s^{\eta_1}$。这给 (1)，$s$ 不够小时用普通二阶界。对 (2)，在 $y$ 和原点各用到距离 $|y|/3$ 为止的独立径向收缩，内端付 $(3s/|y|)^{3+\eta}$，测试端付 $(C'm/|y|)^b$，再用[分离球配对](../stress/radial.md#两个任意径向态的分离配对)。若不扣去 $K$ 的低能，仍有 (2) 删去整个 $(s/|y|)^{3+\eta}$ 的版本。

## 同一个伸缩多项式

取径向 $\rho\in C_c^\infty(B_{1/4})$，积分为一。$H$ 为单位球内中心化的内部不变普通读数，空间不要求旋转不变。给定任意 $\zeta\in\mathbb R^3$，$L\ge1$，$0<s\le1$，定义
$$
    \mathcal T_\lambda=
       \int_{O(3)}\int_{\mathbb R^3}
       \frac{1}{(\lambda L)^3}
       \rho\!\left(\frac{y}{\lambda L}-O\zeta\right)
              \langle(OH)_{\lambda s,y}R_F\rangle\,dy\,dO .
$$
这里 $OH$ 表把全部球内的磁窗一起正交变换。令 $E$ 为 $(0,3]$ 内所有不同径向能量，取
$$
   P(t)=\prod_{l=1}^J\left[
          \frac{t-2^l}{1-2^l}
             \prod_{d\in E}\frac{t-2^{3+l-d}}{1-2^{3+l-d}}\right]
        =\sum_j a_j t^j,\qquad \lambda_j=2^{-j}.
$$
则 $\sum a_j=1$，而且
$$
      \boxed{\quad
        \left|\sum_j a_j\mathcal T_{\lambda_j}\right|
            \le C_{p,J}\mathcal A \|H\|_p L^{-3}
                              (s^{3+\eta}+L^{-J-1}).
      \quad}                                                       \tag{3}
$$
三为谱点时保留各因子的重数。

对 $\rho$ 在 $-O\zeta$ 处按 $y/(\lambda L)$ 作 $J$ 阶 Taylor。余项用 $C_J |y|^{J+1}(\lambda L)^{-J-1}$ 控制。由普通二阶及 (2) 的不扣低能版，有
$$
              \int |y|^{J+1}|\langle(OH)_{\lambda s,y}R_F\rangle|\,dy
                                  \le C\mathcal A\|H\|_p .
$$
这里确界及余项界只用 $\rho$ 的全局导数界，故对 $\zeta$ 一致。所有倍率固定，故得到 (3) 中 $L^{-J-1}$ 一项。常数项系数 $\rho(-O\zeta)$ 不依赖 $O$。先平均 $H$，此时双方正交群都不变，[无权局部积分](../exit/broad.md#插值与结论)直接给 (3) 中 $s^{3+\eta}$ 的界。

对 $l>0$ 的每个单项式 $y^\alpha$，固定 $O$，记 $\mathscr D_{1/2}$ 为球内归一伸缩。把 $P(t)$ 写成 $(t-2^l)P_l(t)$。令
$$
                   K=P_l(2^{3+l}\mathscr D_{1/2})(OH).
$$
它的普通 $p$ 阶范数至多 $C_J\|H\|_p$。能量 $d$ 上 $\mathscr D_{1/2}$ 乘 $2^{-d}$，故 $K$ 满足 (1) 的投影条件。于是
$$
     \sum_j a_j\lambda_j^{-3-l}\langle(OH)_{\lambda_j s,y}R_F\rangle
       =2^{3+l}\langle K_{s/2,y}R_F\rangle-2^l\langle K_{s,y}R_F\rangle.
$$
(1) 中两份接触项精确抵消。对 $y^\alpha$ 乘积积分，内区付固定的 $m$ 幂，外区用 (2)。因此所有非常数项也满足 (3)。这一消去没有用 $n_{R_F}$ 的高次矩为零。

## 有限报告表的顶面

取 $\epsilon>0$，$L=\epsilon^{-1}$，网格中心 $x_i\in B_L$，宽度 $\epsilon$，点数 $n\le C\epsilon^{-6}$。对[匹配路径](../exit/stokes.md#真场缩向各自中心)取 $v_i=x_i$，$v_*=0$。对每个倍率 $\lambda$，将所有中心、锚点及窗同时变换为
$$
           x\longmapsto \lambda(Ox+L z),\qquad \text{窗宽 }\lambda\epsilon .
$$
$z$ 按密度 $\rho$ 取，$O$ 均匀，所有窗均按基场磁维数归一。令 $\ell$ 是数据的内部不变光滑函数，各倍率使用同一函数。记
$$
   \mathcal Z_\lambda=
       \mathbb E_{O,z}\operatorname{Cov}\left(
                   \ell(Y(U,v_*))+\sum_{k=1}^3 T_k,\ R_F\right).
$$
这里 $T_k$ 是变换后表的[有向单纯形项](../exit/stokes.md#分块外微分)，相应的 $v_*$ 是变换后的锚点。假定在真实基场的报告律下
$$
         \|\ell\|_8\le Cn,\qquad
         \|\partial_I\ell\|_8\le C_k n^{k/2}
                                 \quad(1\le |I|=k\le3).             \tag{4}
$$
固定 $U=C_0\log(1/\epsilon)$，$s=2Le^{-U}\le1$。则
$$
       \left|\sum_j a_j\mathcal Z_{\lambda_j}\right|
        \le C\mathcal A\,\epsilon^{-33}
                  \big(\epsilon^{\eta(C_0-1)}
                               +\epsilon^{J+4-3C_0}\big).           \tag{5}
$$
特别地可先取 $\eta(C_0-1)>100$，再取 $J>3C_0+100$ 和 $b\ge J+5$。

确实每一固定单纯形参数下，设未变换的顶面中心为 $v$，有 $|v|\le L$。全部真实信号的窗都在
$$
       y=\lambda( L z + O(1-e^{-U})v )
$$
的 $\lambda s$ 球内。路径微分只沿顶面取，每个单纯形坐标微分信号至多付 $C_p e^U L/\epsilon$ 的普通固定阶矩，由[速度界 (4)](../exit/stokes.md#真场缩向各自中心)。把报告噪声先积掉、读数中心化，并缩回单位球。由 (4) 及 Hölder，所得 $H$ 的四阶范数至多 $C n^{k/2}(e^U L/\epsilon)^k$，锚点项至多 $Cn$。归一到单位球后读数与 $\lambda,z$ 无关，对 $O$ 只把全部窗一起转动。尤其 $\ell$ 中的导数始终在真实报告律下取值。代入 (3)，$\zeta=(1-e^{-U})v/L$。顶面至多有 $n^k$ 个元组，故各项普通范数的总和至多
$$
                 C\big(n+\sum_{k=1}^3 n^{3k/2}(e^U L/\epsilon)^k\big)
                                     \le C\epsilon^{-33}e^{3U}.
$$
再乘 $L^{-3}(s^{3+\eta}+L^{-J-1})$ 即为 (5)。

对两份高斯报告密度的对数比，(4) 只须两份信号每分量二阶矩有界及基场任意固定阶矩有界。任一密度相对于 $(2\pi)^{-n}$ 的值，由 Jensen 至少为 $\exp(-C(n+|Y|^2))$。给定 $Y$ 的后验下，残差 $|Y-X|>t$ 的概率至多 $\exp(C(n+|Y|^2)-t^2/2)$，故固定阶矩的根为 $O_p(\sqrt n+|Y|)$。对数密度 $k$ 阶导数是至多 $k$ 阶残差矩的多项式，总次数至多 $k$，这由微分高斯核及商法则直接得到。因此有 (4)。若用两场各自归一的单位格律定义 $\ell$，各倍率下的第二场整体系数应为 $(\lambda\epsilon)^{\Delta_Q-\Delta_P}$，以保持同一份离散函数。撤回这一系数时仍需使用[共同单位](unit.md)及振幅一阶扣除。
