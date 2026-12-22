# 梯度记录的三次方代价也控制指数矩

## 定理

用[参考边恢复](edge.md)的全部假设。先验 $\mu$ 只需在三维格上满足统一单点条件下界 $\rho>0$，$N\ge1$。给定梯度高斯记录 $Y=t\nabla s+\sqrt t\,\xi$，令 $s,s'$ 按同一后验 $\nu_Y$ 独立抽取。则对任意有限支撑的实向量系数 $f$，
$$
 \boxed{\quad
      \log\mathbb E\exp\langle f,s-s'\rangle
                          \le C_{N,\rho}(1+t^{-3})\|f\|_2^2 .
 \quad}                                                             \tag{1}
$$
左边也控制 $\log\mathbb E\exp\langle f,s-\nu_Y s\rangle$。与[逐点去偏及截断](entropy.md)相比，这里在全部分量数得到三次方，且没有使用先验的具体相互作用。证明需要在每个空间尺度按测试系数选择是否继续取远处的参考边。

## 一　两种尾部

仍用[参考边的记号](edge.md#二逐边的真实恒等式)，$x=\nabla s$，$P_i^{(m)}$ 是在根 $i$ 处只用前 $m$ 条参考边的多项式，令 $u=t\wedge1$，$\epsilon=c_1 u^2$。把 $c_1$ 取得充分小。在真实梯度上 $\|C_r(x)\|_{\rm op}\le1$。除了该页的二阶界，还有
$$
 \Pr\{\|U_m(x)\|_{\rm op}> C e^{-c\epsilon m}\}
                                       \le C e^{-c m}.               \tag{2}
$$
此式在给定不涉及这些边端点的全部外部自旋后仍成立。确实，对任意实单位行向量 $v$，
$$
             |vC_r(x)|^2\le 1-\epsilon |v d_r|^2.
$$
取 $1/\epsilon$ 次幂，右边至多为 $e^{-|v d_r|^2}$。给定除 $a_r$ 外的自旋，$|v d_r|^2\le4$，而其条件均值至少 $\rho/N$。故这个指数的条件均值至多为 $1-c_0$。对 $U_m$ 的每一行以归一化的前缀行作 $v$，由后向前迭代，原行的 $2/\epsilon$ 次绝对矩至多为 $(1-c_0)^m$。零行可略过。Markov 不等式及对行求和给 (2)。

对 $m=1,2,4,\ldots$，记
$$
      D_{i,m}=P_i^{(2m)}(x)-P_i^{(m)}(x),\qquad
      R_{i,m}=s_i-P_i^{(m)}(x).
$$
则 $|D_{i,m}|\le 2\|U_m(x)\|_{\rm op}$，$|R_{i,m}|\le\|U_m(x)\|_{\rm op}$。由 (4) 型的真实恒等式，这里右边用的是同一根 $i$ 的乘积。对 $D_{i,m}$ 还可用去偏记录
$$
 \widehat D_{i,m}=\mathbb E_{\xi'}(P_i^{(2m)}-P_i^{(m)})
                                  (Y/t+\mathrm i\,\xi'/\sqrt t).
$$
它给定自旋后的均值恰为 $D_{i,m}$。存在半径 $C m^{1/3}$ 的支持盒，给定盒外全部自旋及盒外边噪声后，
$$
      \mathbb E\big[|\widehat D_{i,m}|^2\mid\text{外部}\big]
                                   \le C u^{-1}e^{-c\epsilon m}.     \tag{3}
$$
这里取盒足够大，使所有用到的边两端都在盒内。(3) 由[复高斯上的尾估计 (7)](edge.md#四总噪声只付一次-t-1)及条件 Jensen 得到。该处每次收缩只用单点条件下界，故给定盒外仍可逐次进行。另有一个初始项 $D_{i,*}=P_i^{(1)}(x)$，它满足同样的有界性和 (3) 中 $m=1$ 的估计，(2) 型上界在初始项只需放大常数。

## 二　一个尺度上的小系数与大系数

固定 $m$，令 $Z_i$ 为 $D_{i,m}$ 或 $R_{i,m}$。暂令 $g_i$ 为该尺度的测试向量。用至多 $p_m=\lceil C_0 m\rceil$ 种颜色将上述支持盒分成各色内无交集的族，固定 $C_0$ 足够大。存在 $\delta>0$，当
$$
  |g_i|\le2\delta\quad\text{且在使用 }R_{i,m}\text{ 时 }|g_i|\ge\delta
                                                                         \tag{4}
$$
有
$$
 \log\mathbb E\exp\left(\sum_i g_i\cdot[Z_i(s)-Z_i(s')]\right)
                   \le C m u^{-1} e^{-c\epsilon m}\sum_i|g_i|^2 .   \tag{5}
$$
可取只在部分根求和，初始项按 $m=1$ 且无残差处理。

记 $b_i=p_m g_i$。若 $|b_i|\le1$ 且 $Z_i=D_{i,m}$，取 $V_i$ 为 $b_i\cdot\widehat D_{i,m}$ 截到 $[-1,1]$ 的值。给定盒外后，$A_i=b_i\cdot Z_i(s)-V_i$ 绝对值一致有界。因去偏恒等式，$|\mathbb E[A_i\mid\text{外部}]|$ 至多为未截断项条件二阶矩，$\mathbb E[A_i^2\mid\text{外部}]$ 也至多为其四倍。故 (3) 及有界区间上的指数二次上界给
$$
 \mathbb E[e^{\pm2 A_i}\mid\text{外部}]
                   \le\exp(C |b_i|^2 u^{-1}e^{-c\epsilon m}).        \tag{6}
$$

其余情形取 $V_i=0$。此时 $|b_i|\ge\min(1,\delta)$，且 $|b_i|\le2\delta p_m$。用 (2) 及 $|Z_i|\le2$，
$$
 \mathbb E[e^{\pm2 b_i\cdot Z_i}\mid\text{外部}]
       \le \exp(C |b_i| e^{-c\epsilon m})+C e^{-c' m+4|b_i|}.
$$
取 $\delta$ 充分小使 $4|b_i|\le c'm/2$，这也给 (6)。初始项直接用有界性即可。

对一组颜色中的各盒依次使用 (6)，其它同色盒中的因子在当前盒外可测。这不要求给定外部后所选各盒条件独立。对不同颜色用 Hölder，得
$$
 \log\mathbb E\exp\left(\pm2\sum_i[g_i\cdot Z_i(s)-V_i/p_m]\right)
       \le C p_m u^{-1}e^{-c\epsilon m}\sum_i |g_i|^2 .
$$
两份后验与记录各自的联合边缘均为原联合律。对上式用 Cauchy–Schwarz 消去同一份记录函数，得到 (5)。

## 三　逐点决定最后一层

给初始层和各个二进尺度分配正权
$$
      w_*=c_2\sqrt\epsilon,\qquad
      w_m=c_2\min\{\sqrt{\epsilon m},(\epsilon m)^{-1}\}.
$$
取固定 $c_2$ 充分小使权和不超过 $1/2$，因为两段都是几何级数。对每个 $i$，若 $|f_i|\ge\delta w_*$，整个读数直接以
$$
             2|f_i|\le C\epsilon^{-1/2}|f_i|^2
$$
控制。这些项从此略去。对剩下非零的 $f_i$，用初始项，随后找到首个满足 $|f_i|\ge\delta w_m$ 的 $m$。在这一步之前使用 $D_{i,m}$，在这一步使用 $R_{i,m}$ 并停止。于是每点恢复 $s_i$ 本身。因 $w_m/w_{m/2}\ge1/2$，且 $w_1=w_*$，给 (5) 的向量 $g_i=f_i/w_m$ 全满足 (4)。零系数点无需处理。

对各尺度用权重 $w_m$ 作 Hölder，另加初始项，所得上界至多
$$
 C u^{-1}\left(w_*^{-1}+
               \sum_{m\text{ 二进}}\frac{m e^{-c\epsilon m}}{w_m}\right)
                        \sum_i |f_i|^2
                   \le C u^{-1}\epsilon^{-1}\sum_i|f_i|^2 .
$$
最后一步在 $\epsilon m\le1$ 时求和 $\sqrt{\epsilon m}$，另一段求和 $(\epsilon m)^2e^{-c\epsilon m}$，两者均有界。这证明无穷格上的 (1)。

## 四　有限周期格

在[周期参考边](edge.md#一疏开的边及不穿过它们的电流)允许的范围内取最大二进数 $M$，于是 $M\ge c V$，有限多个小盒可直接按有界性处理。上节程序只执行到 $m<M$。对尚未停止的根，最后余项为 $R_{i,M}$。由 (2)，对 $Z=|R_{i,M}|$ 有
$$
                    \mathbb E e^{Z^2/a_M^2}\le 2,\qquad
              a_M=C(e^{-c\epsilon M}+M^{-1/2}).
$$
确实在 (2) 的好事件上由第一项控制，在补事件上用 $Z\le1$ 和第二项，选择 $C$ 足够大。故 $R_{i,M}(s)-R_{i,M}(s')$ 的任一单位方向读数有次高斯参数 $C a_M$。例如两份之差关于零对称，二阶指数矩用两边缘和 Cauchy 得到，再将双曲余弦展开，用 $\mathbb E |X|^{2k}\le2 k! A^{2k}$ 即可由 $\mathbb E e^{X^2/A^2}\le2$ 推出所述界。无需不同根独立，按 Hölder 及 Cauchy，全部余项有次高斯参数
$$
                    C a_M\sum_i |f_i|\le C\epsilon^{-1/2}\|f\|_2 .
$$
给它使用前面留出的 $1/2$ 权重即可，仍得到 (1)。

## 五　均匀场

由[两份后验与相对熵](entropy.md#两份后验)的证明，若 $\mu_h$ 是 $\mu$ 乘以 $e^{h\sum_i X_i}$ 的归一化倾斜，$\rho_0,\rho_h$ 为相应记录律，则
$$
        0\le D(\mu\Vert\mu_h)-D(\rho_0\Vert\rho_h)
                          \le C(1+t^{-3})V h^2 .
$$
对 $|h|\le1$，$\mu_h$ 的单点条件下界仍固定，故交换两种律也成立。在三维零场周期模型、固定 $N\ge3$ 与体磁化率不可和的 $\alpha$，由[小场压强下界](field.md#不可和时的积分下界)可在[相对熵公式 (7)](entropy.md#对均匀小场的后果)取更弱的记录 $t=h^{1/6}$。事实上 $h^2 t^{-3}=h^{3/2}=o(P_\alpha(h))$。这里还未控制任意确定性弱场下的后验，平均律是从原信号生成记录所得。
