# 角流谱的八次幂上界及荷二根的必要条件

**研究推导，待复核。** 三维临界自由 XY，$X_r$ 为普通二点盒和。写
$$
   g_r=G_{0,re_1},\qquad b_r^2=\langle z_0^2\bar z_{re_1}^2\rangle,
   \qquad q_r=b_r/g_r,\qquad V_r=r^{3/2} b_r,\qquad
   A=2+\sup_{r\le R} X_r/r^{3/2}.
$$
$b(R)=\widehat K_{00}(0,1/R,0)+2-2\cos(1/R)$ 仍是[角流谱](../../ward/step.md#谱量与结论)。有
$$
   \boxed{\qquad
     R b(R) \lesssim
      1+A^6 \sum_{\substack{1\le d\le C R\\ d\ {\rm dyadic}}}
          (d/R)^{1/2} V_d^2\,\big(1+\log_+(A/V_d)\big)
                  \lesssim A^8 .
    \qquad}                                                        \tag{1}
$$
常数与 $R$ 无关。不需要 W。如果取 W 且无纯接触子列，在任何普通上纪录 $X_r/X_R\le C(r/R)^{3/2}$（$1\le r\le R$）上，有更简洁的
$$
            R b(R)\lesssim 1+A^8 q_R^2 (1+\log_+(1/q_R)).           \tag{2}
$$
当前还不能将右端压至常数。

## 计入各个端距

用[两次访问 (1)](root.md)的 $D_h(x,y)$。以下每个格点期望先在足够大的有限自由盒中作，$D_h$ 上界可取自由穷竭上极限。取[多边形](polygon.md)最后一节给下界的固定向量场 $a$，支在 $Q_L$。对每个二进数 $s\le R$ 用 $h_s=\max(1,\lfloor s/32\rfloor)$，并令
$$
 \mathcal D_{s,d}=
  \limsup_{\rm box}
  \sup_{\substack{x,y\in Q_{(L+16)R},\ d\le|x-y|<2d\\
                         |x-y|\ge\max(1,s/4)}}
                                D_{h_s}(x,y).
$$
空确界取零。按[弦数 (3)](root.md#由两个短段控制弦数)，
$$
        \limsup_{\rm box}\mathbb E_0\sum_\gamma N_s(\gamma)^2
             \lesssim R^3\sum_{s/8\le d\le C R} d^3\mathcal D_{s,d}.
$$
本页对 $d,s$ 的求和一律只取二的幂，$C$ 足够大。由[逐级线积分 (3)–(4)](polygon.md#线积分)，方差的平方根至多为各项平方根乘 $(s/R)^2$ 后的和。提取 $(s/R)^{1/4}$ 用 Cauchy–Schwarz，得到
$$
       R b(R)\lesssim R^{-1}
             +\sum_{s\le R}\left(\frac sR\right)^{1/2}
                      \sum_{s/8\le d\le C R}
                                    s^3d^3\mathcal D_{s,d}.          \tag{3}
$$
这里将固定测试的方差换成横向谱用[正时间系数](polygon.md#由方差取回横向谱)。这一算式没有使用软停止的过环估计。

用[单根低尾 (5)](root.md#一个根步数的低尾)，以轴值单调性放大 $K^{(2)}_{xy}\le b_d^2$。由普通轴值压缩有 $g_s\lesssim A s^{-3/2}$，对固定倍数内大于 $R$ 的半径也成立。于是
$$
       s^3d^3\mathcal D_{s,d}
            \lesssim A^6 V_d^2
                \left(1+\log_+(A/V_d)+\log_+(d/s)\right).
$$
对 $s\le 8d$ 求和即得 (1) 的第一步，第二步用 $V_d\lesssim A$，因 $b_d\le g_d$。在 (2) 的假设下，由[荷比区间界 (7)](../spectrum/transfer.md#普通二点与荷二的区间比较)与普通上纪录，对任意固定小 $\epsilon>0$，
$$
                  V_d\lesssim_\epsilon (R/d)^\epsilon V_R,\qquad
                  V_R\asymp A q_R .
$$
把 (1) 中的不减函数 $v^2(1+\log_+(A/v))$ 按此放大，取 $\epsilon<1/4$ 即得 (2)。

## 无须先验角流谱界的检验

取[同一列上纪录](../spectrum/rank.md)及 W、无纯接触。则对每个固定 $0<\epsilon<1/2$，必有
$$
  \boxed{\qquad
    \max_{\substack{s\le R,\ s/8\le d\le C R}}
               (s/R)^\epsilon s^3d^3\mathcal D_{s,d}
                           \longrightarrow\infty .
          \qquad}                                                 \tag{4}
$$
反之，只要该最大值在子列上有界，(3) 的几何级数就一致可和，每个 $s$ 只多 $O(1+\log(R/s))$ 个 $d$。这和[电荷迫使谱发散](charge.md)矛盾。

(4) 可以只在 $R/A^{C_\epsilon}\le s\le R$ 的范围取最大值，因为上节给单项 $s^3d^3\mathcal D_{s,d}\lesssim A^8(1+\log_+(d/s))$，可取 $C_\epsilon=20/\epsilon$，且 $A\to\infty$。所以 $s,d$ 都至少为 $R^{1-o(1)}$。在固定比例尺度 $s,d\asymp R$ 上，若用 $2x-2y$ 图按本身的总质量归一，$s^3d^3 D_{h_s}$ 与
$$
             \mathbb E_{2x-2y}
                       \left[d_xd_y\,\frac{m_R^2}{L_x L_y}\right],
                  \qquad m_R=R^3 b_R ,
$$
同阶，常数可依赖固定比例，因荷二在这种距离与轴值可比。靠近 (4) 所容许的更小尺度时，仍应保留 (3) 中的实际权重。此检验针对同一份荷二源上的两条链，未把它们当作独立普通桥。

[起点无快离](../clock/start.md)对于普通桥只给控制趋零阈值的概率。即便对这里的荷二根得到同一概率结论，也还需对很短的初始段作加权估计才能用于 (3)。
