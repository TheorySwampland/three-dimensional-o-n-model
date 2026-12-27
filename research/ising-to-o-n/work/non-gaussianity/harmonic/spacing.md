# 真格面最后一段以前，全部远处旧步都有空带

**研究推导，待复核。** 取[全程活动位置](ceiling.md#真实到达及停留)的普通桥和 $\Lambda_m$，这里 $N=3,4$。两枚体窗 $w,f$ 分处高度区间 $J$ 的上下两侧，起窗在下，间隙均至少 $cR$，$J$ 为长度 $\asymp R$ 的整数区间。首次入 $x_1=b$ 的时刻记为 $\sigma_b$，入点 $y_b$。读真步和实际停留。令
$$
 p=\limsup_{s\to\infty}\log_s(s^3 b_s),\qquad
 x=\limsup_{s\to\infty}\log_s X_s,\qquad
 \nu=\tfrac32(p-1),\qquad \eta=\tfrac12(3-x).
$$
假设 $3p+x<6$，故 $\eta>\nu$。取 $b$ 在 $J$ 上独立均匀，$D=\lceil R^\delta\rceil$，$0<\delta<2-p$。不需 W。以下先在固定大盒 $Q_{CR}$ 限制到达 $\sigma_b$ 前留盒，记指示为 $\mathbf1_{\mathcal C}$，允许先在周期体积证后取上极限。

## 去掉活动点权的远段变差

任给 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
   \mathbf1_{\mathcal C}\int_0^{\sigma_{b-D}}
       \left|\frac{d}{dt} G_{q_t}(y_b,f)\right|\,dt
       &=O_{\Pr}\!\left(\Lambda_m R^{(p-1)\nu+\epsilon}
                                                  D^{\nu-\eta}\right),\\
   \mathbf1_{\mathcal C}
   \left(\#\text{从 }\sigma_{b-D}\text{ 至 }\sigma_b\text{ 的步}\right)
       &=O_{\Pr}\!\left(R^{p-1+\epsilon}D\right).
 \end{aligned}}                                                     \tag{1}
$$
在首行对 $y_b$ 求响应时每份路径的 $y_b$ 固定，求导只在 $q_t$ 上做。因次行，留下的整个末段距 $y_b$ 至多同阶。两行也可分别表为除去一批高度与路径对以外的确定界，例外按联合律为负幂概率。这里的距离只用步数，并不把后段的条件期望占时当成实际直径下界。

固定小量 $\xi>0$。对所有 $1\le d\le cR/2$ 的二进整数，平均到每个高度时，$\sigma_{b-d}$ 至 $\sigma_b$ 在大盒内的步数至多是 $C d/R$ 乘全路在该盒内的步数。确实每一步至多属于 $d$ 个区间，由当时的最高层决定。按[单处访问数](infinite.md#非爆炸与局部访问)、[命中与实际时间](gate.md#已经命中时的任意阶)及[一访盒和](../twoplane/average.md#远端在壳上平均)，全路在大盒的步数期望为 $O(R^3 b_R)$。具体地，先给定两枚真端，命中后从该点重新出发的访问数期望有统一上界。再以未筛选桥的精确命中率换为占时，最后收两体窗。故除负幂概率外，
$$
        \#\text{从 }\sigma_{b-d}\text{ 至 }\sigma_b\text{ 的步}
                           \le P d,\qquad P=R^{p-1+\xi}              \tag{2}
$$
在留盒事件上对上述全部 $d$ 成立，小幅减小 $\xi$ 后也包括任意整数 $d$。由 $p\ge9/8$ 可使 $P\to\infty$，故在下文 $L\le C'R$ 时 $L/P=o(R)$。

取 $1\le L\le C'R$ 的距离档 $L\le|I_t-y_b|_\infty<2L$。当 $t<\sigma_{b-D}$，最高层与 $b$ 相差至少 $D$。当 $L\ge4PD$，再取 $d=\lfloor L/(2P)\rfloor$，由 (2)，$t$ 必在 $\sigma_{b-d}$ 前。故所需每份积分在[隔带变差 (1)](../arrival/frontcost.md#在真点检验)的范围内，可用空带宽
$$
                        d_L\asymp \max(D,L/P).
$$
只要 $L\ge D/2$ 即可取 $1\le d_L\le L$，较小的档没有贡献。对下一步估计仅须调小固定比例以使最高层**严格**低于所取面，且 $f$ 在 $y_b$ 上方至少 $d_L$。因障碍位置的探针在该页已经取过最大值，不为选 $y_b$ 支付额外点数。用 (1) 所需的加权版本，即在积分中乘 $q_t(I_t)/G_{q_t}(I_t,f)$，在满足 (2) 的部分得到期望上界
$$
      C_\xi R^\xi \sum_{L\ {\rm 二进},\ L\ge D/2} L^\nu d_L^{-\eta}
                 \lesssim_\xi R^\xi P^\nu D^{\nu-\eta}.
$$
第二步把两处几何级数在 $L\asymp PD$ 分开。对加权积分用 Markov，再乘[活动响应 (1)](ceiling.md#真实到达及停留)的全程上确界，取 $\xi$ 充分小即得 (1)。

## 转成首达点的必要上冲

设 $R^3 b_R=R^{p_0+o(1)},\ R^3g_R=R^{x_0+o(1)}$。取 $\delta$ 使
$$
    a_m+\delta(\eta-\nu)-(p-1)\nu>1/2,\qquad
    a_m=\frac{m(3-p_0)-(m-1)(3-x_0)/2-3}{m^2-1}.
                                                                    \tag{3}
$$
当 $x_0<2$ 时，存在 $\zeta>0$，使除负幂例外外，留盒时有
$$
              \sup_{t\le\sigma_{b-D}}G_{q_t}(y_b,f)
                                 \le R^{-1/2-\zeta}.                \tag{4}
$$
只须用 (1) 及原图 $G(y_b,f)\lesssim\sqrt g$。例如 $p=x=p_0=x_0=9/8$ 时，取 $m=4$，允许任意 $263/480<\delta<7/8$。取 $\delta=9/16$ 时，只剩 $R^{11/16+\epsilon}$ 步，(3) 左端为 $327/640$。

再取 W 及[无死亡](outward.md#结论)的共同子列，从零出发读真实无限桥。上述普通终窗可取固定高面上的正侧光滑包络窗 $f$，令 $b$ 在 $[c_1R,c_2R]$ 的整数中均匀，$0<c_1<c_2<\infty$。以下常数 $\zeta$ 可缩小。为精确使用起窗混合，保留一枚独立随机平移 $a$，按以零为中心的光滑体概率窗取值。把普通终窗同步读为 $f_a(i)=f(i+a)$，将它支撑的下界预先取得充分高。则
$$
 \boxed{\quad
   \Pr_{0,\infty}\!\left\{
     H_{y_b}(q_{\sigma_b})>R^{(2-x_0)/2-\zeta},\
      \frac{G_{q_{\sigma_b}}(y_b,f_a)}
           {G_{q_{\sigma_{b-D}}}(y_b,f_a)}\le R^\zeta
                \right\}\longrightarrow0 .
        \quad}                                                       \tag{5}
$$
同时上述末段步数仍满足 (1) 次行。确实先在平移后的原图上，把 $a$ 当真实起点。按[共同高面的换端](fixedheight.md#在每个指定高度读磁行)使用无限桥对普通镜像桥前缀的一致绝对连续，普通桥取 $w$ 为体概率除以 $\sqrt g$，$f$ 取足够高的镜像窗。实际面高是 $a_1+b$，条件于起点的每个高度权至多 $C/R$，故仍可用 (1)、(4)，$J$ 预先放宽。留盒限制由[六面触面界](../twoplane/cut.md#跨盒桥)先固定盒再放开。对于 $\sigma_b$ 的报告，密度比正是 $\sqrt g H_{y_b}(q_{\sigma_b})/G_{q_{\sigma_b}}(y_b,f_a)$，在无限桥概率下紧。结合 (4)，取 (5) 中 $\zeta$ 小于 (4) 所用余量的三分之一即得。未将较早时刻在非活动点 $y_b$ 的普通响应换为无穷远响应。

(5) 把大响应限在真正末段的放大上，尚未控制该段放大的概率。
