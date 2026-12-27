# 两路用同一剩余配分的伸展指数障碍

**原格下界，待复核。** 三维最近邻临界自由 XY，$g_L=G_\infty(0,Le_1)$，$b_L^2=C_\infty(2\cdot0-2Le_1)$，$\Gamma_L=L^3 b_L$。依赖[真实桥的短时下尾 (2)–(3)](../screening/collar.md#两个命中事件)，不预设全格距极限。这里证明[双路余项 (7)](touch.md#非负的充分条件)的非负右端在原格上必然很大；即使不取正部，[逐次数 Gram (7)](../aperture/gram.md#到达边界以前)中所用的误差在**无场模型**中已经很大。故该特定试探向量的直接 Cauchy 估计不能证明[任意外角下的软磁比较](test.md)。这不排除改换试探向量或直接估计有号差。

## 结论

取最大范数盒 $V=Q_L$，$H=\partial Q_L$，$U=V\setminus H$，普通边完整。$L$ 充分大。取 $f\ge0$ 支在 $Q_{\lfloor L/4\rfloor}$ 内，$\|f\|_1=\sum_i f_i$。自环 $a=A_{ii}\ge0$ 不随位置变，用 Gram 时如上游取 $J+2aI$ 正定。记 $\mathcal B_h$ 为[双路余项 (7)](touch.md#非负的充分条件)右端，$\mathcal E_h$ 为其中左端，对应场 $h$ 任意支在 $H$。有常数 $c>0$ 使
$$
 \boxed{\qquad
      \mathcal B_h\ge c\|f\|_1^2\exp(c\Gamma_L^2/L^3),\qquad
      \mathcal E_0\ge c\|f\|_1^2\exp(c\Gamma_L^2/L^3).
           \qquad}                                                  \tag{1}
$$
前式对 $a=0$ 也成立。后式在 $a=0$ 时指按[交叠积分 (8)](../aperture/gram.md#到达边界以前)定义的有号量，不要求仍有 Gram 正性。由于 $\Gamma_L^2/L^3\gtrsim L^\delta$，$\delta>0$，固定次数多项式不能支付此费。

## 物理单路与两次使用

用上游的 $\nu_j^a$ 表示从 $f$ 出发首次到达 $j\in H$ 的路径测度，含出发次数的降序积分，尚不含配分比。用上标 $0$ 表示不放自环，场仍由下标区分。则
$$
                  \nu_j^a(dt)=e^{a\sum_x(1-t_x)}\nu_j^0(dt).
                                                                    \tag{2}
$$
事实上非自环的步列固定后，若在一个点离开 $k\ge1$ 次，则额外的 $l$ 次自环可放在各次离开以前，共 $\binom{k+l-1}{l}$ 种。由降序积分，单点测度的倍率为
$$
       \binom{k+l-1}{l}a^l(1-t_x)^l
                     \frac{(k-1)!}{(k+l-1)!}
                    = \frac{a^l(1-t_x)^l}{l!}.
$$
未离开的点 $t_x=1$，相乘求和即得 (2)。

记 $Z_*^0$ 为在 $H$ 硬钉同一方向、无自环的配分，$W_*(t)=Z_*^0(t)/Z_*^0(\mathbf1)$。所有路径均保留 $t|_H=1$。置
$$
          D_j(dt)= W_*(t)\nu_j^0(dt),\qquad
          P_j=D_j(1),\qquad P=\sum_{j\in H}P_j .
$$
$D_j(1)$ 表示总质量。由[硬壁的径向积分 (9)](../aperture/gram.md#到达边界以前)，
$$
                  P=\sum_i f_i m_i(\mathbf1).
$$
$m_i$ 为硬钉磁化。$D_j$ 的和是从 $f$ 到整个硬壁的一条真实路，$T_x=1-t_x$ 为实际时间。这里也可先把硬壁写成 $U$ 上的非负纵场 $h_x^*=\sum_{y\in H}J_{xy}$，末步至 $j$ 只是把场端按原边拆分；质量为 $K_{h^*}(f,h^*)$，其中 $K_{h^*}$ 指横向核。径向积分每次从当前剩余平方振幅降到较小的值，同[实际时间的密度](../../os/vector/suffix.md#时间密度)。因此在远离起点和场端的完整带上可用[短时下尾](../screening/collar.md#两个命中事件)。

具体取厚度 $\asymp L$、夹在半径 $L/3$ 和 $2L/3$ 间的壳，所有路都得穿过，壳上没有场。该文 (2) 及固定比例的 (3) 给出常数 $c_0>0$，使
$$
      \sum_j D_j\left\{\sum_{x\in U} T_x\ge c_0\Gamma_L\right\}
                                      \ge P/2 .                    \tag{3}
$$
另外 $P\gtrsim \|f\|_1 g_L$。给定 $H$ 外及 $H$ 上真角时，每个 $i$ 与 $i+2L e_1$ 的点积条件均值至多 $m_i(\mathbf1)$，由[全对齐](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)。对全格自由态平均得 $m_i\ge g_{2L}\gtrsim g_L$。故 (3) 左侧有某个 $j$ 至少给出 $c L^{-2}g_L\|f\|_1$。这只需一个多项式下界。

## 两路之间的正因子

对 $s,t\in[0,1]^V$，$s|_H=t|_H=1$，有
$$
 \log\frac{W_*(st)}{W_*(t)W_*(s)}
                          \ge c_1\sum_{x\in U}(1-s_x)(1-t_x).       \tag{4}
$$
证明时对原边 $e=xy$ 写 $u_e=\sqrt{t_xt_y},\ v_e=\sqrt{s_xs_y}$，记
$F(u,v)=\log Z$，边强取 $\beta_\chi u_e v_e$。为形成混合增量，两组变量分别由 $u,v$ 沿线段增加至全一。任意两边的混合导数中，乘积协方差项非负，因 Ginibre；固定正方向可由无限大正场取得。同一条内边还多出
$$
             \beta_\chi E(s_x\cdot s_y)\ge c\,u_e v_e .
$$
此处括号内的 $s_x,s_y$ 指自旋。确实删去其它边并撤场以后为 $I_1(\beta_\chi u_e v_e)/I_0(\beta_\chi u_e v_e)$，在 $[0,1]$ 上有上述线性下界。两次积分便至少贡献 $c(1-u_e^2)(1-v_e^2)$。每个 $x\in U$ 与另一内点相邻，且 $1-t_xt_y\ge1-t_x$，一边至多算两次，得 (4)。

给定 (3) 后所选的 $j$，只保留 $D_j$ 在 (3) 中的事件，归一为 $\pi$，其原质量为 $p_0$。取两条独立的 $\pi$ 样本。则
$$
 \begin{aligned}
 I_j&=\iint W_*(ts)
              \exp\!\left(a\sum_x(1-t_x)(1-s_x)\right)
                                         \nu_j^0(dt)\nu_j^0(ds)\\
    &\ge p_0^2\exp\!\left(c_1\sum_{x\in U}
                                   (E_\pi T_x)^2\right)
      \ge p_0^2 \exp(c_2\Gamma_L^2/L^3).                            \tag{5}
 \end{aligned}
$$
第一步用 (4) 及 Jensen，末步是 Cauchy。可见自环造成的代价以外，完整普通边本身已经产生足够的正因子。

## 传回交叠误差

用 $\langle v_R,v_R\rangle_h$ 表[上游的双线性式 (4)–(6)](../aperture/gram.md#降一次数)在出界向量上的值。即使不取 Hilbert 范数，仍有代数恒等式
$$
    \mathcal E_h=
       \langle v_R,v_R\rangle_h-\langle v_R,v_f\rangle_h,\qquad
    \langle v_R,v_f\rangle_h
        =E_h|\textstyle\sum_i f_i s_i|^2-L_h(f)
                                      \le \|f\|_1^2 .               \tag{6}
$$
确实第一式直接由 $v_{Du}=v_f-v_R$ 展开；第二式的直接项 $L_h(f)$ 非负。若不用自环，系数式的分部积分及 $M^n$ 在 $n_j=0$ 时第 $j$ 行列为零依然成立，后者也由 $K_{ij}$ 的振幅因子和整性看出。所有系数级数在有限图的紧集上绝对收敛。硬钉可用正场趋于无穷取得各积分式，按 (2) 有固定图的有限控制，归一配分比在全正或无场下至多一。

在无场图或 $H$ 硬钉图，出界向量的双线性式为
$$
       \sum_{j,k\in H}\iint
           \frac{K_{jk}(ts)}{Z(\mathbf1)}
                                    \,\nu_j^a(dt)\nu_k^a(ds).
$$
各项非负。$j=k$ 的对角点积为一；硬钉图在 (2) 的变换后该项正好是 (5) 的 $I_j$。无场图也至少为 $I_j$，因路径只改变触及 $U$ 的键，Ginibre 给出撤掉硬钉后归一配分比只增。结合 (6) 得
$$
              \mathcal E_0,\ \mathcal E_* \ \ge I_j-\|f\|_1^2.      \tag{7}
$$
最后，[两路正上盖](touch.md#非负的充分条件)中 $h$ 只出现于配分比，任意角比全对齐大，全对齐比硬钉大，前一步用[相位 Rayleigh](../../lee/phase/rayleigh.md)。所以 $\mathcal B_h\ge\mathcal B_*\ge\mathcal E_*$。由 (3)、(5) 和 (7)，用[普通与二荷的幂次](../screening/collar.md#一座小盒上的时间代价)把 $L^{-4}g_L^2$ 吸入伸展指数，即得 (1)。

在无场图上直接项满足 $0\le L_0(f)\le\|f\|_1^2$，因出界后点积非负。故即保留上游 (7) 的分式，它给出的下界也至多是 $\|f\|_1^2$ 乘伸展指数小量。这里起因是两条独立内路在同一剩余配分上取平方。单路时间的严格超三半增长本来用于屏蔽，在此恰好迫使这个平方代价过大。
