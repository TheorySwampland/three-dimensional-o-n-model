# 确定剂量下只需要原图的两个二阶磁矩

**研究推导，待复核。** 固定有限整数 $N=d+e\ge2$，三维最近邻单位球面铁磁模型，按[确定剂量的末端比较](../slow/leaner.md#只用一次末端比较)取周期磁化率端点、二荷纪录和同侧几何。可以完全去掉双曲余弦倾斜与随机开关。所需的终时条件只含原图的四阶条件矩。下文不声称已经取得高分量所需的终时符号或动态输入。

## 原图与终时条件

记 $\mu$ 为零场原图，实轴不乘 $\sqrt2$。取正交分块 $A,B$，维数 $d,e$。$X,Y$ 为两块各一根实轴，$f$ 为[同侧磁窗](../discovery/front.md#把两枚磁端留在同一侧)，单色二阶矩为一。记
$$
      q_i=|s_i^A|^2-d/N,\quad U=X_f^2,\quad W=Y_f^2,\quad
              D=1-\mathbb E_\mu X_f^4/3 .
$$
设 $I$ 为报告薄盒，固定足够大的整数 $n$ 后送 $R\to\infty$。记 $a=1/2,\ \tau=n^{-2},\ \mathcal Y=R^3 b_R^2,\ |I|\asymp R^3 n^{-a}$。初始输入为
$$
     c b_R\le H_i=\mathbb E_\mu[(X_i+\mathrm iY_i)^2
                            (X_f-\mathrm i Y_f)^2]
                     \le C b_R\qquad(i\in I),
        \qquad \|\operatorname{Cov}_\mu(q_I)\|_{\rm op}\le C\mathcal Y .
$$
所需的一侧位置下界也可用[八分体](../larger/octant.md#只向一侧选盒)，算子界见[任意轴的静态估计](../slow/axisbound.md)。本页只用上述数值输入。由完整旋转对称及逐点平方和固定，有
$$
       \operatorname{Cov}_\mu(U,-W)=D,\quad
       \operatorname{Cov}_\mu(U,q_i)=\frac e{4N}H_i,\quad
       \operatorname{Cov}_\mu(-W,q_i)=\frac d{4N}H_i .              \tag{1}
$$
事实上 $H_i/4=\mathbb E[(X_i^2-Y_i^2)X_f^2]$，由四十五度旋转得
$2\mathbb E[X_iY_i X_fY_f]=\mathbb E[(X_i^2-Y_i^2)X_f^2]$ 即可。

每个 $i\in I$ 在自己的一单位时段以 $\tau/\mathcal Y$ 作独立高斯报告，终时充分统计量
$$
                   V_i=\sqrt{\tau/\mathcal Y}\,q_i+\xi_i .
$$
假设在 $\mu$ 上有[长段的动态估计 (6)](../positive/active.md#在保留概率下的动态)，对下文所用的有界目标成立并有[确定剂量版](../slow/leaner.md#只用一次末端比较)的公共停时与通过事件的代价。如果
$$
  \boxed{\qquad
     \mathbb E_\mu\operatorname{Cov}_\mu(U,W\mid V)
                        \le C D+o_n(\tau n^{-a}),
       \qquad}                                                       \tag{2}
$$
则 $D$ 在上述纪录上的极限下界严格正。允许只沿一列 $n\to\infty$ 取 (2)。若只求反驳 $D\to0$ 的某一列，也只须在该列上证明 (2)。

## 低阶截断

用 $L=C_0\log n$，$U_L=\min(U,L),\ W_L=\min(W,L)$。由[单实轴的磁指数界](../traceaxis/tilt.md#与普通源相同的交错)或普通磁 Wick 矩上界，
$$
              \|U-U_L\|_2+\|W-W_L\|_2\le n^{-30}
$$
可取 $C_0$ 充分大。对任何报告的条件协方差均值，改为截断版本至多付 $C n^{-30}$，由条件投影收缩即得。初始协方差向量的误差不用逐点除以 $b_R$，确实
$$
    \sum_{i\in I} |\operatorname{Cov}_\mu(U-U_L,q_i)|^2
               \le\|\operatorname{Cov}_\mu(q_I)\|_{\rm op}
                                   \|U-U_L\|_2^2
               \le C\mathcal Y n^{-60}
$$
另一轴同理。

在[活动期间的估计](../slow/leaner.md#只用一次末端比较)中分别用 $U_L/L$ 和 $1-W_L/L$，它们已由原图给定且位于 $[0,1]$。将该处的结论乘回 $L^2$。若记 $T=U,-W$，用 $c_{Ti}(0)$ 表 (1) 中的未截断协方差，$c^L_{Ti}(t)$ 表截断后的后验协方差，$\pi_t$ 为公共通过概率，$\sigma$ 为停时，$J_t$ 为活动位置，则
$$
 \begin{aligned}
 \mathbb E_\mu\int_0^\sigma\sum_{i\in J_t}\frac{\tau}{\mathcal Y}
      \left| c^L_{Ti}(t)-\frac{\pi_t}{\pi_0}c_{Ti}(0)\right|^2dt
  &\le C L^2[\tau(\tau+n^{-10})+n^{-20}]+C\tau n^{-60}\\
  &=o_n(\tau n^{-a}).
 \end{aligned}
$$
因为每个位置只用一单位时段，$\pi_t/\pi_0\le2$，最后的初值替换已由整条向量的估计支付。用同页的实数乘积下界和 $\pi_t\ge1/2$，两截断协方差相乘的剂量积分至少为 $c\tau n^{-a}$，对足够大的 $n$ 成立。提前终止到实际末端的损失至多 $2L^2\Pr(\sigma<M)$。协方差漂移及去截断给出
$$
      D+\mathbb E_\mu\operatorname{Cov}_\mu(U,W\mid V)
                                    \ge c\tau n^{-a}.
$$
与 (2) 合并即得所述下界。这里无需在 $R\to\infty$ 以前观察任何开关。

## 一份标量和一份无迹量

写
$$
       S=\frac1N\sum_{j=1}^N(s_f^j)^2,\quad
       T=\sum_{j\in A}(s_f^j)^2-d S,\quad
       \widehat S=\mathbb E_\mu[S\mid V],\quad
       \widehat T=\mathbb E_\mu[T\mid V].
$$
在给定 $V$ 后仍有两块各自的共同正交对称，故
$$
       \widehat U=\widehat S+\widehat T/d,\qquad
       \widehat W=\widehat S-\widehat T/e .
$$
因此 (2) 等价于
$$
    \boxed{\qquad
       \left\|\widehat S-1+
               \tfrac12(1/d-1/e)\widehat T\right\|_2^2
        \ \ge\
          \tfrac14(1/d+1/e)^2\|\widehat T\|_2^2
                            -C'D-o_n(\tau n^{-a}).
          \qquad}                                                  \tag{3}
$$
确实左边减右边的完整二次项是
$\operatorname{Cov}(\widehat U,\widehat W)
   =-D-\mathbb E_\mu\operatorname{Cov}_\mu(U,W\mid V)$。
等分时只须比较标量和无迹分量的预测平方。特别可以把 (3) 当作终时条件，无需后验均值的点态单调性。式 (2) 也只问两个二阶磁读数的平均后验协方差；在三、四分量并分别选两个至多二维的块时，由[振幅格条件](../cascade/switch.md#两个相反方向的开关)已逐份非正。
