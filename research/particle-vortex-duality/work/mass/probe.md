# 由正场质量和四阶压强检验零场质量，不用柱曲率

**研究定理，推导待复核。** 三维最近邻自由 XY，任意 $R\to\infty$，$0<b_R<\beta_\chi$。用临界点积盒和 $X_R$、$v_R^2=X_R/R^3$，记
$$
    h_R(H)=\frac H{R^3v_R},\qquad
    \Psi_R(H)=R^3[P_\infty(b_R,h_R(H))-P_\infty(b_R,0)],\qquad
    \mu_R=Rm_{\rm ax}(b_R).
$$
$m_T$ 是在第一轴有场时第二轴的整层指数质量。没有热尺度、临界几何、柱曲率或磁投影的假设。

## 结论

有
$$
 \boxed{\begin{aligned}
     &\liminf_R\mu_R>0\\
     {}\Longleftrightarrow\quad&
      \exists H_0>0:\ \liminf_R Rm_T(b_R,h_R(H_0))>0\\
      &\quad\text{且}\quad
      \liminf_{H\downarrow0}\frac{\log^6(2/H)}{H^3}
          \limsup_R[2\Psi_R(H/\sqrt2)-\Psi_R(H)]=0 .
 \end{aligned}}                                                     \tag{1}
$$
若沿同列有 $\Psi_R\to\Psi$，最后一行可等价换成 $\Psi$ 在零点有四阶 Peano 展开，或在零点附近实解析。后两种替换均保留正场条件。对[真实热曲线](../thermal/bulk.md)取 $b_R=b_R(t)$，左侧即 $\mathfrak m(t)>0$。这把[周期读数的判据](fourth.md)推广到无柱界，代价是最后一行的对数幂从三改为六。没有独立证明某个热剂量必满足两项条件。

另有逐格距的定量版，$0<H_0\le1$，记
$$
       a_R=\min(1,R m_T(b_R,h_R(H_0))),\qquad
                   \mathcal K_R=-\Psi_R^{(4)}(0)\ge0 .
$$
有绝对常数 $C$ 使
$$
       \boxed{\quad
         a_R\le C\mu_R+
          C H_0\,[\mathcal K_R\mu_R]^{1/4}
                                 \log^{3/2}(2+1/\mu_R).
               \quad}                                              \tag{2}
$$
因而原格四阶响应在该单位下一致有界时，若零场质量塌缩，所有有界正场的标度质量也必须塌缩。这里的 $\mathcal K_R$ 是先取全格的真实四阶量，与极限状态方程的四阶导数要区分。

## 放回正场单位

取 $\zeta=h=h_R(H_0)$，$r=R$，暂准许 $0<H_0\le H_+$，常数可依赖 $H_+$。记 $\chi_T=M(h)/h$。由[正谱尾 (5)](perpendicular.md#正交场的重叠比较)将 $\chi_T$ 截在 $C R/a_R$ 内，再用 $2K\le G_{\beta_\chi}$，得到
$$
     \chi_T\le C a_R^{-3}X_R,\qquad
        h^2 R^3\chi_T\le C H_0^2 a_R^{-3}.                         \tag{3}
$$
其中临界大盒和用 $O(a_R^{-3})$ 个边长 $R$ 小盒覆盖，每个小盒的和至多 $C X_R$。例如将平移后盒和夹在两个边长 $2R$ 盒的双和除以 $R^3$ 下方，再用协方差 Cauchy 和中心盒的倍增上界。具体可取边长 $R$ 盒与边长 $2R$ 盒，调平移使每个目标位移都有 $R^3$ 份表示，大盒的自双和可按八个小盒分开作 Cauchy。

记 $f_R(x)=\Psi_R(H_0\sqrt x)$。按[正场横向探针的齐次极限 (9)](perpendicular.md#齐次极限和真实支撑)，
$$
       f_R'(x)=\int_{[0,1]}
                     \frac{d\lambda_R(s)}{1+(x-1)s},\qquad
        A_R=\sup\operatorname{supp}\lambda_R
                 =\frac{h^2}{\alpha_{b_R}^2+h^2}.                  \tag{4}
$$
这里 $\lambda_R$ 是该页以 $\zeta=h$ 测得的横向谱。取 $x>0$，最后在固定 $R$ 可延至 $x=0$。由[割线下界 (2)](slit.md)可得
$$
            1-A_R\le C (\mu_R/a_R)^2 .                              \tag{5}
$$
确实 $\sqrt{1-A_R}=\sin(\arctan(\alpha_{b_R}/h))\le\arctan(\alpha_{b_R}/h)$。

## 跟踪屏蔽常数

若 $a_R$ 一致离开零，(3) 足以直接使用[端点装箱 (2)](packing.md#结论)。为了得到 (2)，这里也在 $a_R$ 很小时记录常数。写 $a=a_R$。若 $A_R\ge1/2$，则
$$
         \lambda_R([A_R-d,A_R])
                  \ge c\frac{a^3 d^{3/2}}
                                  {\log^6(2/(a d))}
                      \quad(0<d\le1/4).                            \tag{6}
$$
下面说明原装箱证明中需要改动的估计。

* 所有有限支撑横探针的根坐标都在 $[0,1]$。固定 $R$ 按 (3) 用[装箱结论 (1)](packing.md#结论)和 (4)，就知道每个有限表的最右坐标至多 $A_R\le1$，这一步无需误差一致。也可直接由荷变量 $h\pm\mathrm i h z$ 在 $|z|<1$ 内的稳定性得到。
* 对径 $v$ 的有限表，有 $p_1\le C(v/a)^3$。在[正交比较 (6)–(7)](perpendicular.md#正交场的重叠比较)中用 $N=C(v/a)^3$，常数均可取为绝对常数或仅依赖 $H_+$。具体地，$|x|\le c/N$ 时 $\sum_i w_iM\le C$，实轴误差由 $e^{-a\,\mathrm{dist}/R}$ 控制，故第 $k$ 个幂和误差至多 $C k(C(v/a)^3)^{2k}e^{-c a\,\mathrm{dist}/R}$。对径 $v$ 的重叠分块，次数可用到 $\epsilon av/\log(2v/a)$。沿[子盒递推](packing.md#子盒控制最近根)取对数时，$v^3$ 改成 $(v/a)^3$。于是对 $n=L/R$ 有
  $$
                   0\le A_R-A_L
                          \le C\frac{\log^4(2n/a)}{a^2 n^2},
  $$
  只需 $an$ 至少是 $\log(2n/a)$ 的充分大固定倍数。递推只对 $v\ge n$ 用此式。
* 取 $n$ 为 $D a^{-1}d^{-1/2}\log^2(2/(a d))$ 至该数加一之间的可用值，便有 $A_L\ge A_R-d/8$。在[分层装箱](packing.md#递增多项式与分层装箱)的第 $j$ 步，$N=C8^{j+1}(n/a)^3$，可用同一个次数上限 $\epsilon an/\log(2n/a)$，误差至多 $C e^{-c(j+1)an}$。故原 (5) 右端最后的误差换为 $C e^{-can}$。
* 用该页[递增的端点检测](packing.md#递增的端点检测)，把 $l$ 取成 $C_{**}\log(2/(a d))$ 的上整，要求在 $[0,A_R-d]$ 上 $P\le\epsilon_1 a^3 n^{-3}$，以支付 (3) 的测度总质量。因 $\log(n/a)\le C(1+\log D)\log(2/(a d))$，取 $C_{**}=C_{\epsilon_1}(1+\log D)$ 仍足够。最后增大 $D$ 使次数 $O(C_{**}d^{-1/2}\log(2/(ad)))$ 满足限制，并使 $C e^{-can}$ 至多为 $c n^{-3}$ 的所需小倍数。于是端点保留至少 $c n^{-3}$，即得 (6)。

## 实场差分

取
$$
                  C_1\mu_R/a_R\le u\le1/4
$$
的任意值，$C_1$ 取充分大。由 (5)，$1-A_R\le u^2$，可在 (6) 取 $d=u^2$。对 $s\in[A_R-d,A_R]$，$1+(u^2-1)s\le3u^2$ 且 $s\ge1/2$，所以
$$
       -f_R''(u^2)
           \ge c\,\frac{a_R^3}{u\log^6(2/(a_Ru))}.
$$
由 (4)，$-f_R''(x)$ 在 $x\ge0$ 不增，零处的值为 $H_0^4\mathcal K_R/12$。因此
$$
 c\,\frac{a_R^3 u^3}{\log^6(2/(a_Ru))}
      \le 2\Psi_R(H_0u/\sqrt2)-\Psi_R(H_0u)
      \le \frac{H_0^4\mathcal K_R}{48}\,u^4 .                      \tag{7}
$$
两侧用 $\int_0^{u^2/2}\int_x^{x+u^2/2}[-f_R''(y)]\,dy\,dx$ 即得。若区间非空，代入 $u=C_1\mu_R/a_R$ 给 (2) 的第二项，区间为空时第一项即够。

若 (1) 右边第一条件成立而有子列 $\mu_R\to0$，则在此子列的每个小固定 $u$ 上均有 (7) 的下界，直接排除最后一行。反向，若 $\liminf_R\mu_R>0$，由 $K_h\le G_{b_R}/2$ 得正场下界，[统一磁场无零盘](zero.md#实际正质量列)及 $\chi(b_R)\le C X_R$ 得 $\mathcal K_R$ 一致有界和原点附近的一致解析界。此处 $\mu_R$ 不必有上界，实际 $\ell\le C R$ 足够。故 (1) 最后一行成立，有极限时它也解析。四阶 Peano 展开显然满足该行，完成证明。
