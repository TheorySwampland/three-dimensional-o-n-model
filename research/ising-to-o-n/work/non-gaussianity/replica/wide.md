# 宽纪录上留侧旧桥以后的实际时间矩

**研究推导，待复核。** 用[两组真点之间的有序二访](crossing.md)的假设。三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点 $\beta_*$ 的平移不变选态，先取热力学极限。令 $r\le R^A$ 为宽二荷纪录，固定 $3/2<\rho<3$，
$$
     B(d)=\max_{1\le l\le d}(l/d)^\rho b_l,\quad
     B(r)\lesssim b_r,\qquad m_r=r^3 b_r,\qquad L/r\ge R^\epsilon ,
$$
其中 $A,\epsilon>0$ 固定，$R\to\infty$。用上一页的 $k=\lfloor R^\gamma\rfloor$，$\gamma<\epsilon/10^7$，$\eta=10^{-6}$，$s=1\vee(rk^{-\eta})$。本页恢复**原始点标签**，不除以 $\sqrt{g_r}$。令 $D=Q_r$，$f=\mathbf1_D/(r^3\sqrt{g_r})$。$\Pi$ 为固定条数的同图普通旧桥，端点是格点概率，$E$ 为它们都在距内盒 $L$ 的同一开侧。$q$ 为扣量后平方半径，$\mu^q_{w,f}$ 是此时新开的实际时间普通桥，质量为 $V_q(w,f)$，$T_D$ 为新桥在 $D$ 内的实际总时间。

## 结论

任意固定 $p\ge1$、$M>0$，除去 $\Pi$ 质量 $O_{p,M}(R^{-M})$ 的例外，在 $E$ 的同一张余图上，对**任意非负新端窗** $w$ 同时有
$$
 \boxed{\quad
       \int (T_D/m_r)^p\,d\mu^q_{w,f}
                        \le C_{p,M} V_q(w,f) .
       \quad}                                                       \tag{1}
$$
不假设 W，不要求 $b_r/g_r$ 有幂次下界或 $2\rho<3$。若 $r\to\infty$，则还有
$$
    \int T_D\,d\mu^q_{w,f}\gtrsim m_r V_q(w,f),\qquad
    \mu^q_{w,f}\{T_D\ge c_0m_r\}\ge c_0 V_q(w,f)
                                                                    \tag{2}
$$
对某固定 $c_0>0$，可依赖 $M$。第一式用[宽纪录下一访恢复](relay.md#结论)和[八分体的一访 (8)](../positive/landing.md#八分体的一访)，如[跨盒续接](continuation.md#归一试验)末段，无需 W。第二式用 (1) 的二阶及 Cauchy，门槛先取一访常数的一半。

同样允许[预定多项式个面、内窗和前缀到达点](../slow/half.md#任意选择前缀和探针)，再对总质量至少 $R^{-A}$ 的任意 $[0,1]$ 筛选归一。只要所选旧前缀全在相应开侧，去掉的概率可小于任意预定负幂。用末边拆分及有限次多项式求和即可。新端点可以看完历史后再选，无需预先列出候选集。由此将[可积纪录上的试验 (2)](../positive/trial.md#结论)推广到宽纪录，保留新桥质量的完整因子。

## 分离标记在余图上的逐腿估计

固定充分大的奇数 $n$，分格公比 $D_0$ 为充分大的固定整数，稍后选定。先令 $w$ 为任意格点。写
$$
   h_x=V_q(w,x),\qquad H_{wz}^q(x)=C_q(2x-w-z),\qquad
   a=\sum_{t\in D}h_t,\qquad u=\sum_{t\in D}\int T_D\,d\mu^q_{w,t}.
$$
暂不乘 $f$ 的常数。对边长约 $d$ 的子胞 $E'\subset D$，取 $l\asymp d/D_0$，设
$$
             d> r k^{-\eta/4},\qquad d\ge d_0(n,D_0)
$$
其中 $d_0$ 是充分大的固定数。若 $x_1,\ldots,x_n\in E'$ 互距及到 $w,t$ 的距离均至少 $l$，$t\in D$，$\sigma_i=\pm1,\ \sum_i\sigma_i=1$，记 $I=\{i:\sigma_i=1\}$。在[两点固定后的真点估计 (1)](pivot.md#结论)好图上有
$$
 \begin{aligned}
 C_q(2\textstyle\sum_i\sigma_i x_i-w-t)
     \lesssim_n B(l)^{n-1}
          \left(B(l)\sum_{i\in I}h_{x_i}
                 +l^{-3}\sum_{i\in I}\sum_{z\in E'}H_{wz}^q(x_i)\right).
 \end{aligned}                                                      \tag{3}
$$
下面说明[原图弱腿估计 (2)](../twoplane/weak.md#从外端交换时保留小比例)所需的每项输入怎样传到余图。

按[首次满足倍增的轴距 (2)–(5)](../twoplane/envelope.md#分离多点)，从 $t_0\asymp\kappa l$ 的二进数开始，以固定公比 $16$ 向下试，取首个满足 $g(t_*/16)\le C_* g(t_*)$ 的 $t_*=t_0 16^{-j}$。$\kappa$ 按 $n$ 选充分小，$C_*>16^{2\rho}$。也可如原图弱腿证明统一换为更大的固定公比。由[宽纪录的普通增长 (1)](../twoplane/regular.md#结论)
$$
        C_*^j g(t_0)\le g(t_*)\lesssim (r/t_*)^\rho g_r,
                  \qquad g(t_0)\gtrsim g_r .
$$
故 $16^j\lesssim r/t_0$，从而 $t_*\gtrsim_{n,D_0}d^2/r$，在这里 $t_*\ge s$。确实 $r k^{-\eta/2}$ 与 $r k^{-\eta}$ 的比趋于无穷，且轴距总是正整数。写
$$
          A_*=g(t_*),\qquad B_*=b_{t_*/64},\qquad
          D_*^2=g(\lfloor l/4\rfloor),\qquad U=B_*D_*/\sqrt{A_*}.
$$
于是 $U\lesssim B(l)$，$D_*^2/A_*\lesssim (t_*/l)^3$，$B_*D_*^2/A_*\lesssim B(l)$。而且 $A_*/D_*^2$ 可按 $n$ 预取充分大的固定下界。

对每个中心 $x_i$，在胞内从指向内侧的轴点附近取辅助点 $y_i$。有 $\gtrsim t_*^3$ 个候选点满足距离介于 $t_*$ 和 $11t_*/10$，且 $V(x_i,y_i)\gtrsim A_*$，见原图弱腿证明。逐腿递推用以下三项。

* 同中心普通配对 $V_q(x_i,y_i)\asymp A_*$，不同中心之间的普通二点均至多 $C D_*^2$，包括各自辅助点。普通端 $t$ 与各中心也用后一项。由真点估计，误差 $O(k^{-1/20} g_r)$ 可吸收。
* 一枚双荷加两个普通伙伴时，用[原图的 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)，上界为 $C B_*$ 乘两个伙伴的普通权，本中心辅助腿付 $\sqrt{A_*}$，其它中心的伙伴付 $D_*$。允许两个伙伴在同点。误差 $O(k^{-1/20} b_r g_r)$ 可吸收，因为 $B_*\gtrsim b_r$、$D_*^2\gtrsim g_r$。
* 两枚异号双荷各带一枚辅助腿时，用[原图的 (9)](../../large-charge/tensorhardy.md#反射一对带辅助腿的双荷)，上界 $C B_*^2 A_*$。该处关于各自近面的反射只在原图作，辅助点的距离上界放到 $11t_*/10$ 后，反射后仍有至少 $t_*$ 的所需距离。四个真点互距至少 $s$，故误差 $O(k^{-1/20} b_r^2 g_r)$ 也可吸收。

其余步骤只是[多个辅助偶极分母及逐腿递推](../../large-charge/tensorhardy.md#多个辅助偶极的分母)。因此不含 $w$ 的一表中，无辅助腿的双荷付 $U$，连着一枚辅助腿的双荷连同该腿付 $B_*\sqrt{A_*}$，孤腿付 $D_*$。这些步骤不要求余图有反射正性。

取第二表为 $\sum_{i\in I}(x_i-y_i)$，其质量至少 $c_n A_*^{|I|}$。冻结两表每个 $i\in I$ 处的一枚共同正腿，从第一表的 $-w$ 作[多标签交换](../../large-charge/labelexchange.md#多标签交换)。若与 $-y_i$ 交换，无 $w$ 表至多付 $C_n A_* U^n$，另一表按普通腿抽取至多付 $C_n A_*^{|I|-1}\sum_{a'\in I}h_{x_{a'}}$。若带同 $+x_i$ 一起转移，无 $w$ 表至多付 $C_n D_*^2 U^{n-1}$，另一表只留一个双荷，至多付
$$
           C_n A_*^{|I|-1}
              \sum_{a'\in I}\big(B_* h_{x_{a'}}+H^q_{w y_{a'}}(x_i)\big) .
$$
这里若 $w$ 先配走，就在余下局部部分用单双荷估计。余下只需将各辅助点独立均匀平均，$D_*^2/A_*$ 把每项 $H$ 的 $t_*^{-3}$ 费用变成 $O(l^{-3})$。除以第二表分母，得到 (3)。

## 不在底层除以局部桥质量

在每轴递分 $D_0$ 份，格点取整，记第 $j$ 层各胞为 $\mathcal E_j$，边长 $\asymp d_j=r D_0^{-j}$。记
$$
        U_j=\sum_{t\in D}\sum_{E'\in\mathcal E_j}
                            \int T_{E'}^n\,d\mu^q_{w,t}.
$$
在 $d_j<d_0$ 的第一层 $J$ 停止。对于 $j<J$，沿[时间标记分格](../twoplane/weak.md#分格自洽)，不够分离的部分至多 $C_n U_{j+1}$，$C_n$ 与 $D_0$ 无关。分离部分用[奇数枚切口](../traceaxis/active.md#普通链的绝对时间)。先考虑 $d_j>r k^{-\eta/4}$，在这一段可以用 (3)。固定 $j$ 时直接采用
$$
          \sum_{E'\in\mathcal E_j}\sum_{x,z\in E'}H^q_{wz}(x)
                         \le\sum_{x,z\in D}H^q_{wz}(x)=2u .
$$
这只用最外盒的一访，避免在很小的胞上引进任意小的局部分母。对另 $n-1$ 枚标记及 $t$ 求和，写 $d=d_j$、$m(d)=d^3B(d)$，得到
$$
 \begin{aligned}
       U_j&\le C_n U_{j+1}
         + C_{n,D_0}(r/d)^3
                  \big(m(d)^n a +m(d)^{n-1}u\big)\\
           &\le C_n U_{j+1}
         + C'_{n,D_0}(d/r)^{(n-1)(3-\rho)-3}
                  \big(m_r^n a +m_r^{n-1}u\big).
 \end{aligned}                                                      \tag{4}
$$
这里 $m(d)/m_r\lesssim(d/r)^{3-\rho}$。选奇数 $n\ge p$ 足够大，特别 $(n-1)(3-\rho)>4$，再取 $D_0>C_n+1$，于是 (4) 的迭代和有界，$C_n^J\lesssim r$。

在最底层用有界胞内 $T_{E'}\le |E'|$，得 $C_n^J U_J\lesssim r^4 a\lesssim m_r^n a$。余下要处理的是 $d_0\le d=d_j\le r k^{-\eta/4}$ 的分离项。

## 细格中先消去任意外端

在这部分允许付出 $R$ 的固定次幂，条件是该幂不随 $n$ 增长。在奇数切口的每张正表上，[与真空交换一枚普通腿](../../large-charge/labelexchange.md#多标签交换)给
$$
       C_q(2\textstyle\sum_i\sigma_i x_i-w-t)
           \lesssim_n\sum_{i\in I} h_{x_i}\,
                     C_q(2\textstyle\sum_\nu\sigma_\nu x_\nu-x_i-t) .
$$
用 $h_{x_i}\le a$，去掉各标记远离 $w$ 的限制。记余下各个 $C_q$ 对 $t\in D$、该层所有胞、胞内仍彼此及离 $t$ 至少 $l$ 的所有标记、所有号表和 $i\in I$ 的和为 $W_j(q)$。它与 $w$ 无关，且
$$
               U_j\le C_n U_{j+1}+C'_n a W_j(q) .                 \tag{5}
$$
每张余表是 $n-1$ 枚双荷和两枚普通腿，全部在 $D$ 内。用[留侧路径的反射 (2)](carrier.md#放在旧桥另一侧的测试)，每项在 $E$ 上的 $\Pi$ 积分至多为常数乘其原图反射范数。反射平方中 $2(n-1)$ 枚双荷互距及到各普通腿的距离仍至少 $l$。由[分离多点 (1)](../twoplane/envelope.md#分离多点)，每枚双荷付至多 $C B(l)$，四枚普通腿只付常数。因此
$$
 \begin{aligned}
      \int_E W_j\,d\Pi
          &\lesssim_{n,D_0} r^3(r/d)^3 d^{3n}B(d)^{n-1}
                     =r^6 m(d)^{n-1}\cdot O_{n,D_0}(1),\\
      \int_E\sum_{\substack{j<J\\d_j\le r k^{-\eta/4}}}
                            C_n^j W_j\,m_r^{-n}\,d\Pi
          &\lesssim_{n,D_0} r^7 k^{-\eta(n-1)(3-\rho)/4}.
 \end{aligned}
$$
第二式用 $m_r\gtrsim1$，按 $d_j$ 的几何级数求和。可按预定 $M$ 先将 $n$ 取足够大，再取 $D_0,d_0$。由 Markov，在好图上第二式中被积的和至多一。式 (5) 的全部分离项在迭代后因而至多 $C'_n a m_r^n$。即使 $a$ 任意小也留下了这个因子。

因 $u\le U_0^{1/n}a^{1-1/n}$，对 (4)–(5) 的迭代式用 Young 吸收，得到
$$
        m_r^{-n}U_0 \lesssim_{n,D_0} a .
$$
用 $v^p\le1+v^n$ 于 $v=T_D/m_r$，补回 $f$ 的常数，即得 (1)。好图只依赖内盒局部读数，最后对 $w$ 作任意非负线性组合，不要求权与历史独立。
