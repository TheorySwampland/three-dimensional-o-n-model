# 平衡扩散上一张普通角图的曲率

**研究推导，待复核。** 取[两张偏移表](heat.md)和[分色计数](slope.md)的有限周期图。给定共同资料 $D$，写 $x_i$ 为 $P$ 平面的平方半径，$d_i-x_i$ 为 $Q$ 平面的平方半径。取 $Q$ 偏移 $t$ 的真实表律 $q$，$P$ 平面保留普通角图。可互换两平面。下文积分只在辅助扩散时间上，原图不加噪声。

## 结论

令 $z_i=\log[x_i/(d_i-x_i)]$，略去零测的端点。写 $q$ 为相对此坐标 Lebesgue 测度的条件密度。用 $F,F_t$ 表普通及偏移角对数配分，令
$$
   H(z)=\nabla_z^2 F(x(z))+C_0 I,\qquad
   L=\Delta_z+\nabla_z\log q\cdot\nabla_z .
$$
取 $C_0$ 为下文的固定充分大常数。由 $q$ 起步作生成元为 $L$ 的平衡扩散 $Z_s$。先按共同边缘 $\gamma_t$ 取 $D$，再作该实验。令 $n$ 为体积，$V_s$ 为任意随机向量，允许依赖整条轨道及附加随机量。只要求存在随机上界 $|V_{s,i}|\le W_i\le1$，记 $b=n^{-1}\mathbb E\sum_i W_i^2$。则
$$
 \boxed{\quad
     \frac1n\mathbb E\int_0^1 V_s^{\mathsf T}H(Z_s)V_s\,ds
      \le C\big[b\log(\mathrm e/b)+t^2\big] .
       \quad}                                                       \tag{1}
$$
在 $b=0$ 处第一项取零。$C$ 与周期及 $0<t<1$ 无关。比如 $Z_0$ 由两份真实表的耦合中 $q$ 一端给出，$W_i$ 可取初始的**平方半径**差的绝对值。用[逐级二次场](../response/ladder.md)的二次费用，固定 $t$ 后送周期趋于无穷，右边可取 $C t^{0.50482}\log(2/t)$。

## 适配真实偏移的非负矩阵

设 $v_i=x_i/d_i$，则 $\partial_i\log x_i=1-v_i$，$\partial_i\log(d_i-x_i)=-v_i$，两式再求一次导数均为 $-v_i(1-v_i)$。由角箭头表示，对数配分关于对数平方半径的 Hessian 为到访数的协方差，梯度为到访数期望。普通角图的到访期望一致有界，见[单点积分](../center/exchange.md#半径平方的单纯形)。因此取 $C_0$ 充分大有 $H\succeq0$，其异点元还由普通角图的 Ginibre 比较非负。记 $N_i^Q(z,t)$ 为给定表后偏移平面在 $i$ 的到访期望，则
$$
    \nabla_z^2\log q\succeq H-B,\qquad
       B=\operatorname{diag}(B_i),\quad B_i=C_0+1+N_i^Q(z,t).
                                                                    \tag{2}
$$
确实 $\log q$ 除常数为 $F(x)+F_t(d-x)+\sum_i\log[d_i v_i(1-v_i)]$，最后一项的同点二阶导数为 $-2v_i(1-v_i)$。本式只用了偏移图对数参数的凸性，不需要其异点协方差非负。

对固定有限图，上述矩阵和 $\nabla\log q$ 在全空间有界，界可读体积，因为角配分在闭半径立方体上的正系数级数连同各固定阶导数绝对一致收敛，且配分至少一。故扩散不爆炸，$q$ 为可逆平衡律。

## 构造正向量

在 $L^2(q)$ 的向量场上有 $L+\nabla^2\log q\preceq0$。具体地，光滑紧支向量场 $u$ 两次分部得到
$$
    \int \big[|\nabla u|_{\rm HS}^2-u^{\mathsf T}(\nabla^2\log q)u\big]q
       =\int \left[\left(q^{-1}\operatorname{div}(qu)\right)^2
               +\sum_{i<j}(\partial_i u_j-\partial_j u_i)^2\right]q .
$$
所以 $\mathcal A=I-L-H+2B\succeq I+B$。取 $\Phi$ 解
$$
                   \mathcal A\Phi=(I+2B)\mathbf1 .                 \tag{3}
$$
这里用加权 $H^1(q)$ 上的形式解即可。固定有限图的零阶项有界，因而上述形式下界也给出对该范数的强制性，常数可读体积。紧支光滑函数可由截断和局部卷积逼近。解由内部椭圆正则性有光滑版本。算子逆保持逐项非负。事实上右侧非负时，解把各分量取绝对值后，二次能量减去两倍线性项不增，因异点零阶项非正。由极小点唯一得非负性。又 $\mathcal A(\Phi-\mathbf1)=H\mathbf1\ge0$，故 $\Phi_i\ge1$。以 $\Phi$ 测试 (3)，由 Cauchy 得
$$
             \int \sum_i(1+B_i)\Phi_i^2 q
                      \le 4\int\sum_i(1+B_i)q .                   \tag{4}
$$
恢复共同资料后，右端为 $O(n)$，由[到访尾的熵试验](slope.md#访问数和小半径)即得。

## 沿轨道积分

令 $R_i=(H\Phi)_i/\Phi_i$。由 $H$ 逐项非负及对称，对任意实 $v$ 有
$$
       v^{\mathsf T}Hv\le\sum_i R_i v_i^2,\qquad R_i\ge0 .
$$
这是对每对非对角元用两倍乘积不超过带权平方和，权取 $\Phi_j/\Phi_i$。由 (3)，$L\Phi_i+(R_i-2B_i-1)\Phi_i\le0$。故
$$
    \Phi_i(Z_s)\exp\left\{\int_0^s(R_i-2B_i-1)(Z_l)\,dl\right\}
$$
为非负局部超鞅，先停在大球边界，再用 Fatou 即可。由 $\Phi_i\ge1$ 和 (4)，设 $T_i=\int_0^1(R_i-2B_i)(Z_s)\,ds$，有 $n^{-1}\sum_i\mathbb E e^{T_i}\le C$。所以任取 $K\ge1$，
$$
  \frac1n\mathbb E\sum_i W_i^2 T_i\le bK+C e^{-K}.
$$
另一项 $\int_0^1 B_i(Z_s)\,ds$ 用平衡性。对到访数的正部 $(N_i^Q-K)_+$ 先用条件 Jensen，再用[熵试验](slope.md#访问数和小半径)，得到
$$
   \frac1n\mathbb E\sum_i W_i^2\int_0^1 B_i(Z_s)\,ds
                    \le C[bK+t^2+e^{-K}].
$$
因 $R_i\ge0$，从 $V_{s,i}^2$ 换至 $W_i^2$ 可在积分前作。相加并取 $K=\log(\mathrm e/b)$ 即得 (1)。

## 尚缺的比较

(1) 允许取初始位移作整段权，但没有给出同一时刻两端位置差的上确界费用。若用相同布朗运动从两份表起步，各自按自己的平衡漂移演化，位置差会受到曲率放大。还需把这份积分预算用于角增压的转移，或控制所需的随时间变化的权。这里也未把平方半径的位移换成无截断的对数位移。
