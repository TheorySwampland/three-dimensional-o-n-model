# 振幅报告中早期创新的放大

**研究推导，待复核。** 在[两块一次投影](../symmetric/projection.md)的确定剂量试验中，若预测在任意小的正剂量有正底，则需要两份费用。第一份是从最终的真实报告对预测求导，沿对数剂量可积。第二份是从创新对真实报告求导，由沿程的正协方差矩阵给出。这里证明后一份在收缩到零的剂量段上仍须有发散的二次矩。此处并未得到相反的上界。

## 试验和结论

三维最近邻铁磁球面模型，$N=3,4$，先在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。沿 $1<\rho<3/2$ 的二荷纪录，取[一份分离盒](appell.md#用分离报告排除四阶亏损趋零)的磁窗和选点集 $I$，$n=|I|$，$b=b_R$。也可取实心盒，或直接使用下列初值。用 $q,F,G,J,D$ 表[单次报告](../symmetric/projection.md#单次报告)的振幅、两枚条件读数、它们的正组合和磁亏损，$D$ 含两块维数的乘积。$J$ 与 $X_f^2-Y_f^2$ 对任何只读振幅的报告有相同预测，减去常数使 $\mathbb E J=0$。用
$$
       Q_i=\frac{q_i}{\sqrt n\, b},\qquad
       w_i=1/\sqrt n,\qquad H=w^\top Q .
$$
初值要求
$$
 \begin{gathered}
      \|J\|_4+\|H\|_2\le C,\qquad
      \operatorname{Cov}(J,H)\ge c,\qquad
      \max_i\sum_j\operatorname{Cov}(Q_i,Q_j)\le C .
 \end{gathered}
$$
分别由磁矩、[同侧响应](../discovery/front.md#逐面测量)及二荷核行和得到。给出
$$
  dY_s=Q\,ds+dW_s,\qquad
  C_s=\operatorname{Cov}(Q,Q\mid Y_s),\qquad
  c_s=\operatorname{Cov}(Q,J\mid Y_s)
$$
及其创新布朗运动 $B_s=Y_s-\int_0^s\mathbb E[Q\mid Y_u]du$，$W$ 为原始独立布朗噪声。终值 $Y_s$ 对此前历史充分。取齐次线性方程
$$
       \partial_t A_{u,t}=C_t A_{u,t},\qquad A_{u,u}=I,\qquad
       M(t)=\mathbb E\|A_{0,t}\|_{\rm op}^2 .
$$
格条件给 $C_s,c_s$ 逐项非负。对 $0\le u\le t$ 有
$$
       A_{0,t}\ge A_{u,t}\ge I\quad\text{逐项},\qquad
       \mathbb E[A_{u,t}\mid Y_{\le u}]= I+(t-u)C_u .              \tag{1}
$$
特别每个预定行、列的绝对和在期望上至多 $1+Ct$，这里用 $u=0$。

令 $\delta=D(1+\log_+(8/D))$，$D=0$ 时置 $\delta=0$。存在固定 $t_0>0$ 小和 $C_0$ 大，对 $C_0\delta\le a<t\le t_0$、$a>0$ 有
$$
 \boxed{\quad
        \int_a^t \frac{\log(1/s)}{M(s)}\,\frac{ds}{s}\le C,
   \qquad
        M(t)\ \ge\ c\big[\log^2(1/a)-\log^2(1/t)\big] .
       \quad}                                                       \tag{2}
$$
例如若 $D\to0$，在 $t=\sqrt\delta$ 已有对数平方的发散。只须证明存在一个固定 $t>0$ 使 $M(t)$ 一致有界，即可得严格正亏损。也可用
$\mathbb E\exp(2\int_0^t\|C_s\|_{\rm op}\,ds)$ 作充分条件。这里 $C_s$ 是实际**平方振幅**的后验协方差。

## 两种导数

由条件协方差的 Itô 公式，
$$
       dC_s=\sum_j K_s^j\,dB_{s,j}- C_s^2\,ds ,
$$
$K_s^j$ 是在第三个指标固定为 $j$ 的条件三阶累积量。故 $C_s A_{u,s}$ 从 $u$ 开始是矩阵鞅。固定格距时 $Q$ 有界，所有这些计算在任意有限区间可积。积分即得 (1) 的期望式。逐项比较由 $C_s\ge0$ 的迭代积分及合成式给出。因而 $M$ 不减。

令 $Z_t=\mathbb E[J\mid Y_t]$，$V(t)=\mathbb E Z_t^2$。有
$$
       dZ_t=c_t^\top dB_t,\qquad
       V'(t)=\mathbb E|c_t|^2,\qquad
       D^B_u Z_t=A_{u,t}^{\top}c_t\quad (0\le u\le t).
                                                                    \tag{3}
$$
最后一式表示对创新沿 Cameron–Martin 路径的导数核。确实路径由
$dY_s=\mathbb E[Q\mid Y_s]\,ds+dB_s$ 唯一确定，漂移关于 $Y_s$ 的导数就是 $C_s$。后验积分对终值求导则为 $c_t$。固定格距时漂移导数有界，沿有限能量方向求差再用线性方程即得。故
$$
        \mathbb E\|D^B Z_t\|_{L^2[0,t]}
                 \le \sqrt{t M(t) V'(t)} .                        \tag{4}
$$
同时 (3) 表明 $Z_t$ 对非负方向递增。它在创新的一阶混沌上投影的二次方为
$$
              \int_0^t|\mathbb E c_s|^2 ds \le C t .              \tag{5}
$$
由全协方差和两份非负创新系数，逐项 $0\le\mathbb E c_s\le c_0$。初值的二范数由 $\|\operatorname{Cov} Q\|_{\rm op}$ 和 $\|J\|_2$ 给出。

## 从小的一阶投影取回导数下界

另由[两块一次投影 (1)](../symmetric/projection.md#单次报告)，$C_0$ 充分大时 $t\ge C_0\delta$ 给 $V(t)\ge c_1>0$。具体把 $H$ 除以其标准差后取该页等剂量轮廓，时间和本页的 $t$ 只相差有界正因子。于是 $\|Z_t\|_1\ge c_2>0$，用四阶上界即可。下面在同一剂量取一份只对**创新**作的高斯噪声平滑。

设 $P_\lambda$ 为相关系数 $\lambda$ 的高斯噪声算子。对标准高斯空间中的递增函数 $L$，$\mathbb E L=0$，$\|L\|_2\le C$，一阶投影二次方 $\le Ct$，有
$$
      \|P_\lambda L\|_2^2\le
            C' t^{c(1-\lambda)}\qquad(1/2\le\lambda<1).
                                                                    \tag{6}
$$
先取 $g_i=\partial_i P_{1/\sqrt 2} L\ge0$，
$\sum_i(\mathbb E g_i)^2\le Ct$。
按次数直接有 $\sum_i\|g_i\|_2^2\le C'$。
用高斯超收缩及一次与二次插值，
$$
  \sum_i\|P_{1/\sqrt 2}g_i\|_2^2
       \le\sum_i\|g_i\|_{3/2}^2
       \le (Ct)^{1/3}(C')^{2/3} .
$$
由高斯 Poincaré 得 $\|P_{1/2}L\|_2^2\le C t^{1/3}$。对 $1/2<\lambda<1$ 将各次能量按 $\log\lambda$ 作对数凸插值，给出 $C t^{\log(1/\lambda)/(3\log 2)}$，即得 (6)。

对 $L=Z_t$，取 $1-\lambda=C_3/\log(1/t)$，$C_3$ 固定充分大，$t_0$ 再取小。由 (6) 有 $\|L-P_\lambda L\|_1\ge c_2/2$。另一面，沿两份独立高斯的旋转作积分，
$$
           \|L-P_\lambda L\|_1\le
                  C\sqrt{1-\lambda}\,\mathbb E\|D^B L\|_{L^2[0,t]} .
$$
确实在每个固定转角，切向高斯与位置独立，故方向导数的绝对均值就是梯度范数均值乘固定常数。以上各步对布朗创新可先取有限分割上的条件期望，使用非负的标准化区间指示作正交坐标。递增性保留，梯度由对原梯度取条件平均再投影得到，故右侧不增；最后加细分割即可。

合并 (4)，得到
$$
           \log(1/t)\le C t M(t) V'(t).
$$
以 $V$ 的有界性及 $M$ 的单调性积分，得 (2)。本页没有把创新的噪声算子认作真实报告的降剂量。
