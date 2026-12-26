# 同一磁报告路径的确定投影与噪声次数

**有限图定理，研究推导待复核。** 在[非负窗](gram.md)的有限表上，保留真实布朗报告的完整历史。以下处理任意多个时刻及同一时刻重复取条件平均。时刻间的桥只乘一个确定次数因子。实际条件重采对应一个正交投影，它的张成向量可以全取非负，但投影本身未必逐项非负。

## 同一个 Hilbert 空间

沿用[半耦合图](half.md)的 $H,Z_0$ 和 $S$。先用单一时钟，$Y_t=tS+B_t$，$B$ 为独立标准布朗运动，$t>0$。置 $Z_t=Y_t/\sqrt t$，$\mu_t=\mathcal L(Z_t)$。给定 $Y_t$ 后，此前报告由独立于真场的高斯桥产生，所以真场给定历史的条件律恰为给定 $Z_t$ 的条件律。

在一个固定的空间上取 $\theta$ 的原 Gibbs 律和一份独立标准高斯 $G$。每个 $t$ 分别将 $Z_t$ 实现为 $\sqrt t S+G$，这一步只实现各自时刻的边缘。令
$$
     \mathcal H=\ell^2(\mathbb N^{2m}\times\mathbb Z^V)
$$
用计数测度，坐标为 $(D,p)$。以 $\gamma$ 表标准高斯，定义酉变换
$$
  (\mathcal F U)(D,p)=
       \int z^{-p}\frac{e^{H(\theta)/2}}{\sqrt{Z_0}}
              \overline{\sqrt{D!}\,H_D(G)}\,
                   U(\theta,G)\,d\theta\,d\gamma(G).
$$
$H_D$ 是[已除阶乘的复 Hermite 多项式](gram.md#两列次数的生成函数)。其乘 $\sqrt{D!}$ 后为正交归一基，可在 (1) 取信号零验证，完备性来自普通高斯多项式稠密。角变量乘密度平方根后取 Fourier 变换即得酉性。

记 $\mathcal U_t f=\mathcal F[f(\sqrt t S+G)]$，$\mathcal V_t$ 为其闭像，$\Pi_t$ 为正交投影，$Q_t=I-\Pi_t$。令
$$
             w_p(\alpha)=[z^p t^\alpha]\,
                      \exp\left(\tfrac12 H+\sum_a t_a S_a\right)
$$
将式中的 $t_a$ 只作形式变量，负次数时为零。这是[条件重采 (1)](half.md#将两列拆成条件独立的同律样本)中的 $r_a=1$。则 $\mathcal V_t$ 有一族非负的张成向量
$$
    \boxed{\qquad
           v_{t,\alpha}(D,p)=(\mathcal U_t H_\alpha)(D,p)
             = \frac{t^{(|\alpha|-|D|)/2}}{\sqrt{D!\,Z_0}}\,
                                             w_p(\alpha-D).
    \qquad}                                                         \tag{1}
$$
这由 Hermite 生成式平移 $\sqrt t S$ 后逐项读出。多项式在 $L^2(\mu_t)$ 中稠密，因为若 $f$ 垂直于所有多项式，则 $f\,d\mu_t$ 的 Fourier 变换为整函数且各阶原点导数全零。这里真场在固定有限图上有界。只保留 $|\alpha|\le d$ 时对应的有限秩投影 $\Pi_{t,d}$ 强收敛到 $\Pi_t$。

## 实际条件重采

对任一平方可积真场及噪声函数 $U(\theta,G)$，其给定 $\sqrt t S+G$ 的条件均值经 $\mathcal F$ 后即为 $\Pi_t\mathcal F U$。例如给定报告再重采一次真场，对真实输入及重采样本各取一个实测试 $F_1,F_2$，其混合期望为
$$
            \langle\Pi_t\mathcal F F_1,\Pi_t\mathcal F F_2\rangle .
$$
这里 $F_i$ 可以同时读真场及当前端点，代入噪声实现时均用 $\sqrt t S+G$。没有将两次重采取成同一份真场。

令 $M_a$ 为 $\mathcal H$ 上的下列算子，
$$
          (M_a u)(D,p)=\sum_x (b_{ix}/\sqrt2)
                                u(D,p-\sigma_a\delta_x).
$$
它由乘 $S_a$ 经 $\mathcal F$ 变换而来，$M_a^*=M_{\bar a}$。记 $m_a=E[S_a\mid Z_t]$，$C_{ab}=E[(S_a-m_a)\overline{(S_b-m_b)}\mid Z_t]$。则在 $\mathcal V_t$ 内，
$$
 \boxed{\begin{aligned}
     \mathcal U_t m_a\mathcal U_t^*
                   &=\Pi_t M_a\Pi_t,\\
     \mathcal U_t C_{ab}\mathcal U_t^*
                   &=\Pi_t M_a Q_t M_b^*\Pi_t .
 \end{aligned}}                                                     \tag{2}
$$
左边的 $m_a,C_{ab}$ 作报告函数的乘子。第一式用条件期望，第二式先压缩 $S_a\bar S_b$，再减去各自压缩后的乘积。由此每个固定次数的后验协方差乘积在同一份投影中计算。更高中心矩也可先按子集展开，未中心化的混合矩只需把若干 $M_a$ 相乘以后作**一次**压缩。

## 早端到晚端的桥

对 $0<s\le t$，令 $J_{s,t} f=E[f(Z_s)\mid Z_t]$ 按同一真实路径计算。置 $N(D,p)=|D|$ 为噪声总次数乘子。则
$$
      \boxed{\qquad
        \mathcal U_t J_{s,t} f
                    =(s/t)^{N/2}\mathcal U_s f .
      \qquad}                                                       \tag{3}
$$
事实上给定 $Z_t$ 以后，$Z_s$ 服从 $\sqrt{s/t}\, Z_t+\sqrt{1-s/t}\,G'$ 的条件律，$G'$ 是新的标准高斯。因此 $J_{s,t}H_\alpha=(s/t)^{|\alpha|/2}H_\alpha$。用 (1) 得到 (3)，再以两边的收缩性推广。等价地，给定真场后两个标准化噪声的相关系数恰为 $\sqrt{s/t}$。反过来给早端求晚端的条件平均要用伴随，即还须在左边加早端投影 $\Pi_s$。

设 $\mathcal C_t^{[k]}$ 表将 (2) 中协方差矩阵分别作用在外积各槽后求和。采用[连续时刻的积分方程 (5)](../sampling/analytic.md#记录移动次数)中的各次协方差插入，先把端点函数的自变量从 $Y_t$ 换成 $Z_t$，保持外积基及分量数值不动。沿 $t_0<t_1<\cdots<t_h$ 的一项在 $\mathcal H$ 上就是
$$
  \mathcal C_{t_h}^{[k]}(t_{h-1}/t_h)^{N/2}
       \cdots
       \mathcal C_{t_1}^{[k]}(t_0/t_1)^{N/2}\,\mathcal U_{t_0} f .
                                                                    \tag{4}
$$
这里每个时刻均使用真实后验。若以 $Y_t$ 为坐标取一次导数，在 $Z_t$ 的表示中另乘 $t^{-1/2}$。式 (4) 是在单个 Hilbert 空间计算**有号传播**，未将各次后验分母分别上盖。固定表的有限次乘积中，所有投影可以同时用有限秩投影强逼近，因为各 $M_a$ 有有限图上的一致算子界。指定有限光滑窗若有变号，可在原图先拆成非负窗再作线性组合；若只保留组合报告，则须投影到这些组合实际生成的子空间，不可替换为扩展后的全部报告。对有额外非线性信号截断的版本，(2)–(3) 仍可在原 $L^2$ 空间计算，但 (1) 的非负性未由这里取得。

若各窗有各自的确定非降正时钟 $T_i(t)$，两色共用同一时钟，各坐标独立布朗运动，则 (1) 中 $t^{(|\alpha|-|D|)/2}$ 改为
$\prod_a T_i(t)^{(\alpha_a-D_a)/2}$，(3) 的乘子改为 $\prod_a(T_i(s)/T_i(t))^{D_a/2}$。这只需逐坐标使用同一高斯桥。位置计划可以先固定。允许同一真磁窗有多份不同时间表。

## 能量中出现的唯一投影损失

在 $\mathcal H$ 中使用高斯外微分 $d_G$。这里改成计数测度，故 $d_G$ 的第 $a$ 个前移系数是 $\sqrt{D_a+1}$，$d_G^*$ 的后移系数是 $\sqrt{D_a}$。在 $\mathcal V_t$ 的多项式 $k$ 形式 $F$ 上有
$$
    \boxed{\quad
      t\langle F,\mathcal C_t^{[k]}F\rangle
         =\|Q_t d_G^*F\|^2
         =\langle F,(N+k)F\rangle
               -\|d_GF\|^2-\|\Pi_t d_G^*F\|^2 .
    \quad}                                                         \tag{5}
$$
投影在每一外积次数上逐系数使用。确实在 $(\theta,G)$ 空间，高斯伴随的第 $a$ 个系数为 $\overline{G_a}-\partial_{\bar a}$。将 $\overline{G_a}$ 写成 $\overline{Z_{t,a}}-\sqrt t\,\overline{S_a}$，则只有最后一项在 $Q_t$ 下留下。故
$$
                Q_t d_G^* F=-\sqrt t\sum_a Q_t M_a^*\iota_a F.
$$
取平方用 (2) 给出第一式；第二式则是[计数同伦 (3)](half.md#普通高斯同伦的适用范围)的酉共轭。特别地，这个损失用同一份真实后验计算。

式 (3) 在第 $n$ 个噪声层只按 $\exp(-n\log(t/s)/2)$ 衰减，(5) 的粗界却允许协方差在该层支付 $n+k$。因此直接比较仍只给[半平面上的能量](../sampling/analytic.md#半平面上的能量)所用的系数 $1/2$。需要在实际传播上对 (5) 右侧的扣减得到进一步控制。非负张成向量并不代表 $\Pi_t$ 保持逐坐标非负。
