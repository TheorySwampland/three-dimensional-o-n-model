# 只在同一反射场下算格点精度尾

取[固定盒镜像判据 (D)](diagonal.md)的自由态、全格距前提及 $D,C,\theta,Q_a,Q_*$。以下把 [两组观测的路径](path.md) 拆成一项只涉及**格点同场**的非负尾积分和一项只涉及**连续磁场**的等式。无需预先假设标准柱曲率有界。采用[严格去掉端点](../endpoint/strict.md)的 $\Delta<3/4$。两项判据本身仍待证明。

## 原格只用共享一份外场

以 $U_i=a^{3/2}\phi_a(ia)$、$U'_i=a^{3/2}\phi_a(\theta ia)$ 记盒及镜像的两组向量，$i$ 取 $D_a$ 中的格点，两个颜色均保留。令 $B_t$ 为标准布朗运动，独立于自旋。定义

$$
 L_t(U)=\exp(B_t\cdot U-t\|U\|^2/2),\qquad
 W_t=\mathbb E_{\rm spin} L_t(U)L_t(U'),\qquad
 R_a(t)=\mathbb E_B\sqrt{W_t}.
$$

以 $\langle\cdot\rangle_{B_t}$ 表按 $L_t(U)L_t(U')$ 重权后归一的格点期望。因逐点长度固定，重权就是在两盒相同位置放完全相同的实向量场，其余位置仍是零外场。写

$$
 J_a(t)=\mathbb E_B\sqrt{W_t}
   \sum_i\left(\langle U_i\cdot U'_i\rangle_{B_t}
             -|\langle U_i\rangle_{B_t}|^2\right).
$$

每个差都非负。格点检验为

$$
       \boxed{\quad\lim_{T\to\infty}\limsup_{a\downarrow0}
                          \int_T^\infty J_a(t)\,dt=0 .\quad}           \tag{L}
$$

确实给定真反射面后两盒在重权的律下仍独立同分布，每个差为相应磁化预测的方差。以 $m=\langle U\rangle_{B_t}$ 记共同磁化向量，两份似然的 Itô 乘积给出

$$
 \frac{dW_t}{W_t}=2m\cdot dB_t+\langle U\cdot U'\rangle_{B_t}\,dt,
 \qquad 2R_a'(t)=J_a(t).
$$

格距固定时信号有界，各项在有限时间可积。此外 $R_a(t)\uparrow Q_a$。若 $X_0$ 为中央真面，则 $W_t=\mathbb E_{X_0}[\mathbb E(L_t(U)\mid X_0)^2]$，所以 $R_a(t)$ 是[混合范数](path.md#两次观测的标量)在左侧读 $t$ 精度报告、右侧给整个真面时的值。用递增路径和有限分割，极限即是左侧恢复真角的值。

## 格点尾本身给出对角积分上界

这里不需要另设两盒的乘积支配。令 $p_a(x,x')$ 是两盒联合密度，$d_x=\sqrt{p_a(x,x)}$。反射 Gram 公式给

$$
           p_a(x,x')\le d_xd_{x'},\qquad \int d_x\,dx=Q_a .
$$

记 $P$ 为两盒的联合律，$P_0$ 为两个真实边缘的乘积。由[乘积支配的真实边缘版本 (2)](../../ising-ii/compact.md#真实边缘下的可积性)，取两参考均为 $d_x dx/Q_a$，得

$$
              \int(dP/dP_0)^{3/2}dP_0\le Q_a .                       \tag{1}
$$

在 $P_0$ 下两盒独立。令 $O=U\cdot U'$，由[全阶阶乘增益 (1)](../arm/moment.md)得
$$
 \mathbb E_{P_0}O^n=\|\mathbb E U^{\otimes n}\|^2
                   \le C^n (n!)^{1-2\eta}
$$
某个 $\eta>0$，故对每个固定 $T$ 有一致的绝对指数矩。Cauchy、高斯积分及 (1) 给

$$
       R_a(T)^2\le\mathbb E_B W_T
            =\mathbb E_P e^{T O}
            \le Q_a^{2/3}\left(\mathbb E_{P_0}e^{3T O}\right)^{1/3}.
                                                                    \tag{2}
$$

若有 (L)，先选一个有限 $T$ 使格距充分小时 $Q_a-R_a(T)\le1$。由 (2) 得 $Q_a\le 1+C_T Q_a^{1/3}$，从而 $Q_a$ 一致有界。代回 (1)，得到**同一个真实样本上**格点镜像重叠 $O$ 在每个固定指数下的一致绝对指数矩。

## 固定精度的反射极限

取连续场关于该面的反射 Hilbert 空间 $\mathcal H$，$F\mapsto[F]$ 为负侧读数的反射向量，内积 $\mathbb E[(\theta F)G]$，这里只写实形式。令 $Y_t$ 为 $D$ 内连续磁场加白噪声的 $t$ 精度观测，$\gamma$ 为纯白噪声律。以 $\Psi_t(y)$ 表向量测度

$$
               E\ \longmapsto\
      [\,\Pr(Y_t\in E\mid\Phi)\,]
$$

对 $\gamma$ 的密度。在本页的全格距前提下，无需先验的 $Q_a$ 一致上界，已有

$$
 \begin{aligned}
 R_a(t)&\longrightarrow R_\Phi(t)=\int\|\Psi_t(y)\|_{\mathcal H}\,d\gamma(y),\\
 \mathbb E_P e^{tO}
   &\longrightarrow \int\|\Psi_t(y)\|_{\mathcal H}^2\,d\gamma(y)<\infty,
                                      \qquad 0<t<\infty .            \tag{3}
 \end{aligned}
$$

给出不把普通报告密度限制到零测对角的证明。对 $n$ 个位置及颜色组成的表 $\mathbf x$，令 $v_{a,n}(\mathbf x)=\mathbb E[\prod_i\phi_a^{c_i}(x_i)\mid X_0]$。其 Gram 矩阵是反射两表后的原磁矩。由[分离反射 Gram 极限](../separated/plane.md#格点条件预测的全部分离差分)，在每表内部位置互异时局部一致收敛，允许两表互相重合。格点核按格胞常值解释。积分对角 $\|v_{a,n}\|^2$ 一致可积。事实上按 Wick 配对上界，跨面边有界，同侧每个位置在原、镜两表各至多有一条边。对两表同侧边的乘积用 Cauchy，分别得到互不相交的二点平方积分，因 $2\Delta<3/2$ 还可同时提高一个小正幂。这也适用于边缘格胞的取舍。

在纯白噪声下，原格条件密度 $\mathbb E[L_t(U)\mid X_0]$ 的 $n$ 阶向量 Hermite 核为 $t^{n/2}v_{a,n}/n!$。总平方范数为 $\mathbb E_P e^{tO}$。将 $t$ 换成 $2t$，用[同场镜像重叠的任意正剂量](../channel/overlap.md)将 $n>N$ 的平方和一致压到 $C_t2^{-N}$。其中 $J$ 取盒与其镜像间的交换矩阵，未配对点行列置零，二点正则变化使两种单位可比，正间隙给一次均值有界。若已有 $Q_a$ 上界也可直接用 (2)。固定 $n$ 时，总平方范数和任意固定有限个位置基的投影 Gram 矩阵均有极限，分别按上面的对角一致可积和 Cauchy 积分。极限即用连续点表反射向量代入。先截阶，再取固定有限位置基，得到有限个白噪声多项式及其向量系数的 Gram 收敛，故向量长度在 $L^2(\gamma)$ 收敛。漏掉的部分由总平方范数收敛及连续极限中的有限秩逼近控制。这就构造了所需的 $\mathcal H$ 值密度。其积分与任意光滑柱磁词配对后，用相应联合矩或有限个报告坐标的特征函数，即得所写向量测度。由此证得 (3)。

置
$$
       Q_{\rm ref}
          =\sup_U\sum_i\Pr(U=i,\theta U=i)^{1/2}
          =\sup_U\sum_i\|[\mathbf1_{U=i}]\|_{\mathcal H},
$$
$U$ 取 $D$ 内固定有限磁窗分箱。由 (3) 有 $R_\Phi(t)\uparrow Q_{\rm ref}$。上界因为任何报告都是对 $D$ 的局部通道，向量测度的总变差不增。有限分割取光滑窗分箱已足够，任一事件在概率中可用这些事件逼近，反射范数至多普通二阶范数。下界由精度增大时有限分箱可解码。于是

$$
 \boxed{\quad
      \text{(L)}\ \Longleftrightarrow\
          \limsup_{a\downarrow0}Q_a\le Q_{\rm ref}<\infty .
       \quad}                                                        \tag{4}
$$

正向先用 (2) 自举再用 (3)。反向直接用 (3) 和 $Q_a-R_a(T)=\tfrac12\int_T^\infty J_a(t)dt$。总有 $Q_{\rm ref}\le\liminf_a Q_a$。

## 连续部分只须在一个正精度处检验

令 $\mathcal M(C)$ 表正侧带 $C$ 内的磁记录。由[反射收缩](../separated/plane.md#连续预测与反射向量)有 $K:\mathcal H\to L^2(\mathcal M(C))$，$K[F]=\mathbb E[F\mid\mathcal M(C)]$，$\|K\|\le1$。只检验一次 $t_0>0$ 的等式

$$
             \boxed{\qquad
       \int\|K\Psi_{t_0}(y)\|^2d\gamma(y)
                    =\int\|\Psi_{t_0}(y)\|^2d\gamma(y).
                          \qquad}                                   \tag{M}
$$

在 (L) 成立时，(D) 等价于 (M)。确实若 (M) 成立，$(1-K^*K)^{1/2}$ 在对 $\Psi_{t_0}$ 积任意有界报告函数后所得的向量上为零。取报告的指数柱函数，先积独立白噪声，只剩 $D$ 中对应磁窗的指数函数乘非零常数。它们张成的反射向量在 $\mathcal H$ 稠密，见[小盒生成](diagonal.md#任意薄带识别全部固定磁窗)。所以 $K$ 等距。对每个 $U$ 用 $C$ 中有限分箱逼近各 $K[\mathbf1_{U=i}]$，可知 $Q_*=Q_{\rm ref}$，由 (4) 得 (D)。

反向，若有 (D)，[整面预测恢复](diagonal.md#连续平面与真格点总变差)给 $K$ 等距，当然有 (M)。因此 (D) 可以拆成**一份格点同场能量尾 (L) 和一个连续有限精度等式 (M)**。后者也可由[真磁迹单圆盘判据](../locality/disk.md)推出，该判据要求整层磁迹本身足够。(M) 允许使用整条薄带中的磁记录。尚未从格点判定这两个非负缺损为零。
