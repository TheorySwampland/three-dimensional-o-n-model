# 整颗星换到高值时不损失对数

研究推导，待复核。四分量模型用[实际活动平面升温](../enhancement/real.md)的记号。保留任意有限有界度图、所有原边强在固定正紧区间。一个活动点的字段 $h_i X_i$ 可取 $0\le h_i\le H$。$F$ 取 $X_x$，也可取活动平面中非负整数幂半径乘一个角余弦词，总次数有界。固定一点 $i$，将与之相接的全部活动边和本点场同乘 $s$，其余强度不动。令
$$
        f(s)=\langle F\rangle_s,\qquad
        d_i(s)=\operatorname{Cov}_s(F,a_i),\qquad a_i=|P_i|^2 .
$$

## 端点式

对任意 $0\le s_0<s_1\le C_0$，
$$
       \boxed{\quad
       0\le f(s_1)-f(s_0)\le C d_i(s_1).
                 \quad}                                             \tag{1}
$$
常数与 $s_0,s_1$ 的间距、外标签的位置、图的大小及场下界无关。在 $s_1$ 固定正下界时，右端可改为该点一条被动边的负响应。允许图上其它位置的活动键为零。即使改动施加在一处**完全关闭的活动点**上，(1) 仍然成立。消去对数的代价是右端只在高值测量，不是关于 $s$ 的微分陈述。

写 $U=\sum_{j\sim i}\gamma_{ij} P_i\cdot P_j+h_i X_i$，$z=a_i$，$Z_s(z)$ 是给定该 $z$ 的配分，$Z_-$ 是删掉本点两块星作用和场后的配分。记
$$
   f_s(z)=\langle F\rangle_{s,z},\qquad
   H_s(z)=\operatorname{Cov}_{s,z}(F,U).
$$
所有 $Z_s(z)$ 和 $Z_s$ 与 $Z_-$ 一致可比。由[真实两平面 (2)](../enhancement/real.md#一条真边只损失一次截断次数)所用的条件符号，
$$
                  f_s'(z)\ge\frac{s}{2z}H_s(z)\ge0 .
$$
再按[双副本逐项正性](../anisotropy/replica.md#逐点展开)，存在非负系数使
$$
      H_s(z)\frac{Z_s(z)^2}{Z_-^2}
          = \sum_{k,l} c_{kl} s^k z^{(k+1+m)/2}(1-z)^{l/2} .
$$
$m$ 是 $F$ 在 $i$ 的显式活动半径次数。$k$ 必须记录本点活动场和全部活动边的指数次数，故这里同时改动整颗星。本点场系数若为零，相应系数也为零。对每项沿 $s$ 积分至 $s_1$ 至多付 $s_1^{k+1}/(k+1)$。另一方面在 $z$ 积分额外乘 $1-z$ 的保留比例是
$$
              \frac{l+2}{k+l+5+m}\ge \frac{c_m}{k+1}.
$$
故本点条件协方差部分合计
$$
  \int_{s_0}^{s_1} E_s H_s(a_i)\,ds
       \le C s_1\int_0^1(1-z)H_{s_1}(z)\,dz
       \le C'\int_0^1 z(1-z)f'_{s_1}(z)\,dz
       \le C''d_i(s_1).
$$
最后一步按 $f_{s_1}$ 的非降阈值分解及 $z$ 边缘密度正下界。不存在 $s$ 或 $z$ 的高次余项。

对全协方差中的另一项，同样的阈值分解给其模至多 $C d_i(s)$，因 $\langle U\rangle_{s,z}$ 有界。未固定半径时 $Z_s^2 d_i(s)$ 关于 $s$ 有非负系数，故 $s\le s_1$ 时 $d_i(s)\le C d_i(s_1)$。积分即证 (1)。左端的非负性直接用活动块的正关联。

## 随机删点的固定区间

在三维偶周期上，活动边强 $\gamma s_i s_j$，场 $h s_i X_i$，被动边强 $K$，其中独立 $s_i$ 以概率 $p$ 取一，否则取零。对固定表取实际配分归一后再对表平均，记 $\mathcal M_\Lambda(\gamma,K,p,h)$ 为 $X_0$ 的这种均值。允许把零换为任意固定 $\lambda\in[0,1)$，仍然使用同一常数。对任意 $0<p\le1$，
$$
   \boxed{\quad
        0\le p\partial_p\mathcal M_\Lambda
                      \le C(-\partial_K\mathcal M_\Lambda).
             \quad}                                                 \tag{2}
$$
确实对给定其它点的状态用 (1)，再对所有 $i$ 求和，得到
$$
       p\partial_p\mathcal M_\Lambda
             \le C\sum_i E[\mathbf1_{\{s_i=1\}}
                              \operatorname{Cov}_s(X_0,a_i)] .
$$
最后用[任一被动边的比较 (2)](../enhancement/passive.md#不动活动平面的上尾比较)即可。其证明只需该条被动边有正下界，允许把其它活动边关掉。由此对任意给定 $K_1<K_0$，取
$p_*=\exp[-(K_0-K_1)/C]<1$，有
$$
       M_\Lambda(\gamma,K_0,h)
                 \le\mathcal M_\Lambda(\gamma,K_1,p_*,h).           \tag{3}
$$
这里左端无删点。沿 $p\downarrow p_*$ 取 $K=K_0+C\log p$，由 (2) 均值不减。常数对 $\gamma,K$ 的固定正紧范围及 $0\le h\le H$ 一致。故若左端热力学磁化正，则右端先取体积下极限后再撤场的下极限亦正。无需预设随机表给定后的唯一性。

## 还需哪一种比较

设 $M(\beta,\beta-q_*,0)=0$，取 $\beta-q_*<K_1<\beta$。对 $\gamma$ 在 $\beta$ 的固定右邻域中，用 $K_0=\beta$ 取上文统一的 $p_*<1$。因而只要证明对于某个 $b>0$，
$$
       \liminf_{h\downarrow0}\liminf_{\Lambda}
          \mathcal M_\Lambda(\beta+b,K_1,p_*,h)=0
$$
就能排除未删点图上的活动升温。此处只损失固定正比例的独立删点，没有随场变小的温差。但未证明这份独立删点一定严格提高阈值。也不能把 (2) 从 $p=0$ 直接积分起步，因为费用是 $dp/p$。
