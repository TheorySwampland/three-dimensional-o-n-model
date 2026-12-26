# 真实协方差的有限程逆算子与逐记录传播

研究推导，待复核。沿用[后验一阶变化](capacity.md)的有限图和记号，取所有跨块边按同一时序 $b_e(s)=1$ 报告，写 $\mathcal B_s=B$。各块内权不必相同。$F,G$ 分处相距 $r\ge1$ 的两个块，距离按跨块图计。下文的估计只用同一物理图中**减弱全部跨块键**的后验协方差，不用对后验做扰动试验，也不需要假定空间或内部方向不变。

## 两个界

在未加测试的反馈轨迹上取
$$
 H_s=\operatorname{Cov}_s(X,X),\qquad
     C_s=B H_s B^{\mathsf T},\qquad L_s=\|C_s\|_{\rm op}.
$$
下标 $s$ 表示读到时间 $s$ 的后验，其跨块作用是 $(1-s)J$，实场为 $Z_s$。对 $0\le t\le s\le1$ 取矩阵解
$$
   \partial_s U(s,t)=C_s U(s,t),\qquad U(t,t)=I.
$$
定义随机非负数
$$
 \begin{aligned}
  \Gamma&=\int_0^1\!\int_0^s\|C_s U(s,t)\|_{\rm op}^2\,dt\,ds,\\
  I_F&=\int_0^1 |B\operatorname{Cov}_s(X,F)|^2\,ds,\\
  D_F&=\operatorname{Var}(F)+\mathbb E[(1+\sqrt{\Gamma})^2 I_F].
 \end{aligned}
$$
$I_G,D_G$ 对称定义。$I_F$ 读取的是在当前报告不动时的普通条件协方差。则
$$
 \boxed{\qquad
    |\operatorname{Cov}(F,G)|\le r^{-2}\sqrt{D_F D_G},\qquad
             \mathbb E I_F\le\operatorname{Var}(F).
       \qquad}                                                     \tag{1}
$$
若 $\Gamma\le K$ 几乎处处，还可令 $\kappa=1+\sqrt K$，得到
$$
 \boxed{\qquad
   |\operatorname{Cov}(F,G)|\le
         2\left(\frac{\kappa-1}{\kappa+1}\right)^r
                    \sqrt{\operatorname{Var}(F)\operatorname{Var}(G)} .
       \qquad}                                                     \tag{2}
$$
例如沿报告有 $L_s\le(s+\epsilon)^{-1}$ 时，$K=1/\epsilon$ 即可。一般有
$$
      \Gamma\le\int_0^1 L_s^2\int_0^s
                    \exp\left(2\int_t^s L_w\,dw\right)\,dt\,ds.     \tag{3}
$$
这些是假设或逐记录估计，实际使用 (1) 时不用把右侧改为所有实场上的最坏值。

## 一阶扰动和传播

先固定 $F$。在[终点线性方程](capacity.md#终点的线性方程)中，令 $v_s=\mathbb E[B d_F\mid\mathcal F_s]$，$k_s=B\operatorname{Cov}_s(X,F)$。由反馈方程在时间 $s$ 求导，
$$
       v_s=k_s+C_s\int_0^s v_t\,dt,\qquad
               v_s=k_s+\int_0^s C_s U(s,t)k_t\,dt .                 \tag{4}
$$
第二式只用线性常微分方程。由 Cauchy，逐样本有 $\|v\|_{L^2(ds)}\le(1+\sqrt{\Gamma})\|k\|_{L^2(ds)}$。后验均值 $\mathbb E_s F$ 是由先验均值出发、扩散系数为 $k_s$ 的鞅。这可由后验分式和 Itô 公式直接得到，故
$$
      \mathbb E I_F=\operatorname{Var}(F)-
                                 \mathbb E\operatorname{Var}_1(F).
$$
对 $U$ 的生成方程取范数给 (3)。在所列特殊上界下，积分中的 $\|C_s U(s,t)\|$ 至多 $1/(t+\epsilon)$，即得 $K$。

## 堆叠在空间块上的算子

写 $H=H_1$。在终点随机向量的实 Hilbert 空间取
$$
      L=I-H^{1/2}\mathcal K H^{1/2},\qquad
         f=H^{1/2}l_F,\qquad w_F=H^{-1/2}d_F ,
$$
用大写 $L$ 无下标表示算子。$H$ 在各块上独立作用，$\mathcal K$ 最多跨一条边，所以 $L$ 有相同的有限传播范围。这里空间支撑是向量的**输出分量**，其取值仍允许依赖全部报告。$Lw_F=f$，$f$ 支在 $F$ 块，$G$ 对应 $g$。由[余量平方](capacity.md#二次型的余量)，$0\preceq L\preceq I$。更精确地
$$
                 L\succeq (1+\sqrt K)^{-2} I
                  \qquad\text{若 }\Gamma\le K .                      \tag{5}
$$
确实对任意适应 $u$，[同一二阶变分](capacity.md#二次型的余量)给
$$
     \|u\|^2-\|H^{1/2}\mathcal A u\|^2
         =\mathbb E\int_0^1\left|u_s-C_s\int_0^s u_t\,dt\right|^2 ds .
$$
按 (4) 的逆变换，上式至少为 $\|u\|^2/(1+\sqrt K)^2$。转到伴随便是 (5)。每张固定有限图都有某个有限的 $K$，因为自旋有界。

同一块上的二阶微分要保留终点条件方差。直接沿 $F$ 试验微分 $\mathbb E\langle F\rangle_{\rm post}$，得
$$
 \begin{aligned}
   \langle f,L^{-1} f\rangle
      &=\operatorname{Var}(F)-
               \mathbb E\operatorname{Var}_1(F)+\|f\|^2
                                  \le\operatorname{Var}(F),\\
   \|w_F\|^2&=\langle f,L^{-1} f\rangle+
                      \mathbb E\int_0^1 |v_s|^2 ds\le D_F .
 \end{aligned}                                                       \tag{6}
$$
第一式的不等号是终点上将 $F$ 线性投影至全部自旋。特别对块内线性测试它是等式。不同块则有
$\operatorname{Cov}(F,G)=\langle f,L^{-1}g\rangle$。

## 两种截断

对任意实多项式 $P$，若次数至多 $r$ 且 $P(0)=1$，则 $(1-P(\lambda))/\lambda$ 次数至多 $r-1$，因而
$$
     \operatorname{Cov}(F,G)=\langle f,L^{-1}P(L)g\rangle
                            =\langle w_F, L P(L)w_G\rangle .         \tag{7}
$$
第一种取 $\lambda=\sin^2(\theta/2)$，
$$
              P(\lambda)=\frac{\sin^2(r\theta/2)}
                                     {r^2\sin^2(\theta/2)}.
$$
这是次数 $r-1$ 的多项式，$\sup_{[0,1]}\lambda P(\lambda)\le r^{-2}$。用 (6) 就是 (1)。第二种用第一类 Chebyshev 多项式 $T_r$，取
$$
       P(\lambda)=
       T_r\left(\frac{\kappa^2+1-2\kappa^2\lambda}{\kappa^2-1}\right)
                     \bigg/ T_r\left(\frac{\kappa^2+1}{\kappa^2-1}\right)
                           \qquad(\kappa>1).
$$
在 (5) 的谱段上其模至多 $2((\kappa-1)/(\kappa+1))^r$。按 (7) 第一式和 (6) 给 (2)。$\kappa=1$ 时 $L=I$，不同块的协方差为零。

## 柱端的可用条件

取[两端同强实场](capacity.md#两端同强实场)的测试和对称分块。截面面积 $S\asymp n^2$，$n/2\le j\le n$，跨块距 $j$。设
$$
   \gamma_a(j,t)=\frac{\mathbb E[\Gamma I_F]}{St}.
$$
由[纵横比较](../../../ising-to-o-n/work/ising-ii/center.md#两面加场和自由端的交比)和全局旋转，
$\operatorname{Var}(tX_L)\le t^2\langle Y_L^2\rangle\le S t$，$Y$ 为另一轴。故
$$
       H_a(j,t)\le\frac{C S t}{j^2}(1+\gamma_a(j,t)).
$$
因而两种端权各有
$$
      \frac1n\sum_{j=\lceil n/2\rceil}^n
                \int_{1/n}^1\gamma_a(j,t)\,dt=o(n)                 \tag{8}
$$
就足以推出自由盒定心。此式尚未证明。这里不再要求对后验均值的对数场导数作平方估计。特别 (8) 的积分没有 $1/t$ 权。
