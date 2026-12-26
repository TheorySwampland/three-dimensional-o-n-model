# 边长倒数的无迹扰动有一致的复零点间隙

**条件定理，研究推导待复核。** 沿用[贴壁分盒](rim.md)的三维临界自由 XY，假设[标准柱曲率](../../os/vector/twist.md)一致有界。取该文边长 $n$ 的立方、三种源、核心外部 $\mathcal E_n$ 及 $\mathcal N_n$。本页先令 $n$ 为二幂。对复参数 $\mathbf z=(z,t,v)$ 写
$$
        S_n=zD_n+tM_n+vP_n,\qquad \rho=\max(|z|,|t|,|v|),
             \qquad Z_n(\mathbf z)=E e^{S_n}.
$$
这里 $D_n$ 允许逐点不同的有界无迹二阶模板乘 $1/n$，$M_n$ 为磁单位，$P_n$ 是同时反号不变的一般有界中心化模板乘 $1/n^2$。均值及 $Z_n$ 只在全格自由态中取。

存在常数 $u>0$，使在 $\rho\le u$ 时所有 $Z_n$ **非零**。定义
$$
        W_n(\mathbf z)=\frac{E[e^{S_n}\mid\mathcal E_n]}{Z_n(\mathbf z)},
       \qquad
        H_n=W_n-1-E[S_n\mid\mathcal E_n].
$$
读数按核心 Gibbs 核取。按 $t\mapsto-t$ 分出 $H_n^+$ 的偶部及 $H_n^-$ 的奇部。由于 $Z_n$ 对 $t$ 为偶函数，这就是把真角表全体同时反号的奇偶分解。有
$$
  \boxed{\quad
       \mathcal N_n(H_n^+)\le N\rho^2,\qquad
       \mathcal N_n(H_n^-)\le N |t|\rho .
     \quad}                                                         \tag{1}
$$
取 $A$ 如前文，定 $H=128 A$。在全格和 $Q_{H n}(c_n)$ 自由图两个参考下，有
$$
       \boxed{\qquad
           E\exp\left(\frac{\log^+|W_n|}{M\rho}\right)\le2 ,
                                      \qquad 0<\rho\le u.
              \qquad}                                               \tag{2}
$$
$W_n$ 在两种图下取**同一函数**，分母始终不变。规定 $\log^+0=0$。常数 $u,M,N$ 均只依赖范围、曲率界和模型。这里通过二阶余项的两个预测范数控制常见事件，通过分色乘积控制大值，不要求盒壁预测本身具有高斯尾。

## 从正对数控制复增量

设复随机函数 $W(w)$ 在单位圆盘的邻域全纯，$W(0)=1$，并有
$$
          E\exp(\log^+|W(w)|/a)\le 2\qquad(|w|=1).
$$
若 $1\le p<\infty$ 且 $2pa\le1$，则
$$
                    \|W(1/2)-1\|_p\le C_p a.                      \tag{3}
$$
逐样本在单位圆周上用归一化弧长。$\Re(W-1)$ 均值零，所以其绝对值的积分等于正部积分的二倍。由非负频率展开，$W-1$ 的第 $k\ge1$ 个系数为实部同频系数的二倍，故
$$
            |W(1/2)-1|\le4\int (|W|-1)_+ .
$$
对 $L=\log^+|W|$ 用 $(|W|-1)_+\le L e^L$ 及假设，右端的 $L^p$ 范数至多 $C_p a$。这是使用模长正对数时恢复复相位的一步。

## 子盒乘积

取一个大二幂 $K$，只须依赖前文常数及下面的分色数。对 $n\ge K$ 令 $m=n/K$，在每个子盒将源参数换为
$$
          \mathbf w=(z/K,\ t K^{-3/2}\sqrt{X_m/X_n},\ v/K^2).
$$
称所得的 $W_m(\mathbf w)$ 为 $W_i$，其余符号带同一指标。假设所有较小的二幂已有非零性及 (1)–(2)。按[核心分离](rim.md#记号)，有
$$
 \begin{aligned}
      \mu(\mathbf z)&=E\prod_i W_i,\qquad
      Z_n(\mathbf z)=\mu(\mathbf z)\prod_i Z_{m,i}(\mathbf w),\\
      W_n&=\mu(\mathbf z)^{-1}
                       E\left[\prod_i W_i\mid\mathcal E_n\right]
                                          \quad(\mu\ne0).
 \end{aligned}                                                       \tag{4}
$$
$\mu$ 仍取全格期望。最后一式使用同一核，也可在两个参考下计算。

定 $p=2K^3$。对每个子盒在本身的大自由参考中把 (3) 用于 $w\mapsto W_{m,i}(2w\mathbf w)$，$a=2M\rho/K$。只须事先要求 $M u$ 足够小，允许依赖 $K$。有
$$
               \|W_i-1\|_p\le C_K M\rho .
$$
全格和母盒的任一参考图中同样成立，亦可在 $Q_{8 A n}(c_n)$ 的自由图中用，因为每个子盒可在正比例余量外切至自己的 $Q_{H m}$ 大自由参考。这里及以下 $K$ 足够大。令
$$
                  V=\prod_i W_i-1-\sum_i(W_i-1).
$$
按有限乘积展开及 Hölder，三个母图中都有 $\|V\|_2\le C_K M^2\rho^2$。全格 $E W_i=1$，故
$$
                 |\mu-1|=|E V|\le C_K M^2\rho^2\le 1/2             \tag{5}
$$
只要 $M u$ 足够小。这证明了当前阶的非零性。

## 两种奇偶性的收缩

令
$$
             U=W_n-1-
                  E\left[\sum_i(W_i-1)\mid\mathcal E_n\right].
$$
由 (4) 即
$$
 U=\mu^{-1}\big(E[V\mid\mathcal E_n]-E V\big)
          +(\mu^{-1}-1)E\left[\sum_i(W_i-1)\mid\mathcal E_n\right].
$$
由 (5) 和三个母图上的二阶估计，$\mathcal N_n(U)\le C_K M^2\rho^2$。对 $t$ 的偶部 $U^+$ 仍如此，对奇部在 $|t|=\rho$ 上用同一界后由 Schwarz 引理给
$$
              \mathcal N_n(U^-)\le C_K M^2 |t|\rho .
$$
这里保持 $z,v$ 不变，取 $\rho$ 为原参数最大模。对向量值函数可先与任意单位范数线性泛函配对。

由于线性项逐盒精确相加，
$$
              H_n^\pm=U^\pm+
                   E\left[\sum_i H_i^\pm\mid\mathcal E_n\right].
$$
每个 $H_i^\pm$ 在全格中心化，支撑在相应的 $Q_{A m}$ 中。用[余项求和 (2)](rim.md#余项的相加)及归纳假设得
$$
 \begin{aligned}
        \mathcal N_n(H_n^+)
          &\le (C_K M^2+C_r N K^{1-2\gamma})\rho^2,\\
        \mathcal N_n(H_n^-)
          &\le (C_K M^2+C_r N K^{1/2-\gamma}) |t|\rho.
 \end{aligned}                                                       \tag{6}
$$
关键是乘 $N$ 的两项常数 $C_r$ 不依赖 $K$。先取 $K$ 使两个系数均至多 $1/2$，再在 $M$ 定下后取 $N\ge 2 C_K M^2$ 即可。

## 正对数的两段控制

记 $L_i=\log^+|W_i|$。由 (4)–(5)，
$$
         \log^+|W_n|
            \le C_K M^2\rho^2+
                \log E[\exp(\sum_i L_i)\mid\mathcal E_n].
$$
对 $b=2/(M\rho)\ge1$ 用条件 Jensen，在全格及母盒的大自由参考中得到
$$
       E e^{b\log^+|W_n|}
                 \le e^{C_K M\rho}
                         E e^{b\sum_i L_i}\le C'_K.                \tag{7}
$$
最后一个不等式给出细节。按子盒的三个坐标指标模 $J$ 着色，其中 $J$ 为充分大的固定整数，使同色的 $Q_{H m}$ 彼此相隔至少 $H m$。各色用[多盒删边](../smoothing/sum.md#两个比较)改成自身大自由盒的乘积，只付 $C^{K^3}$。颜色间用 Hölder，故单盒指数参数至多 $b J^3\le K/(M\rho)$，这里已在事先取 $K\ge 2J^3$。按 (2) 归纳假设，子盒上的每份指数矩至多二。故在 $M u\le1$ 时，$C'_K$ 全然不依赖 $M,N,u$。

另一方面 (6) 成立并取 $N u\le1$ 后，全格上有
$$
    \left\|\frac{\log^+|W_n|}{\rho}\right\|_2
       \le \frac{\|W_n-1\|_2}{\rho}
       \le \frac{\|E[S_n\mid\mathcal E_n]\|_2}{\rho}+2
       \le C_r
$$
由[贴壁线性项 (1)](rim.md#线性项)。因所读区域在 $Q_{A n}(c_n)$，由[反向一致绝对连续](../smoothing/box.md#定理)，$\log^+|W_n|/\rho$ 在两个参考下都一致紧，且紧性只依赖 $r$ 及模型。有限个小盒的同向传递也可由有限能量直接得到。取 $D$ 足够大，使两种参考下超过 $D$ 的概率都不超过 $1/(16 C'_K)$。在此尾上用 (7) 及 Cauchy，在余处用 $e^{D/M}$，便有
$$
             E e^{\log^+|W_n|/(M\rho)}
                        \le e^{D/M}+\tfrac14\le2
$$
只须取 $M$ 足够大。

完整的常数次序为先固定 $K$ 及 $C'_K$，由上述紧性选 $D,M$，再按 (6) 选 $N$，最后令 $u$ 足够小以满足 $M u$ 与 $N u$ 的全部要求。对 $n<K$ 的起始情形，未求和的每个模板模有界，故源除以 $\rho$ 一致有界，界可依赖 $K$。可在上述次序中分别增大 $M,N$、缩小 $u$，用直接的指数展开给 (1)–(2) 和非零性。这样归纳对全部二幂闭合。
