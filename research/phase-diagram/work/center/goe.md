# 用实对称高斯块直接取五维球面极限

**研究推导，待复核。** [五分量的实根构造](real.md#五个分量)还可改成全高斯，并去掉二部性。每个底点有一个独立实对称高斯块，非对角元方差等于块大小。在外代数积分中，它给五个分量以同号的平方项，给第六个分量以反号的项。取最高次时，前五个分量的径向矩比最后一个多两个幂次，因此极限只有五维单位球面。

## 结论

任取有限无自环图的铁磁 $O(N)$ 模型，$N\ge5$。给定五轴外投影，记剩余半径为 $r_i>0$，置 $c_{ij}=\beta_{ij}r_i r_j/2$，$u_i=h_i r_i/2$。令 $s_i=(x_i,y_i,\ldots)\in S^4$ 为这五个分量除以 $r_i$ 后的向量，$\mathcal E_0$ 是对这些向量按均匀概率先验积分并乘上普通作用
$$
                         \exp\left(2\sum_{i<j} c_{ij}s_i\cdot s_j\right)
$$
的未归一化泛函。只考虑保留五轴的场。每个底点取 $m$ 个槽，取以所有槽为指标的**实对称高斯阵** $B$，上三角含对角元相互独立、均值为零。

* 两个底点不同时，槽间元方差为 $c_{ij}$。
* 同点不同槽间元方差为 $m$，对角元方差为 $2m$。

记 $\mathbb E_0$ 为该矩阵的基础期望。对底点复表 $z$，令 $Z$ 为槽上对应的对角阵，写
$$
      a_m=\mathbb E_0(\det B_{ii})^2,\qquad
      f_m(z)=a_m^{-|\Lambda|/2}\det(B+Z),
$$
其中 $ii$ 是单个底点的整块。$f_m$ 为实稳定多项式。则有
$$
 \boxed{\quad
    a_m\sim \frac{m^m(5/2)_m}{\sqrt2},\qquad
    \lim_{m\to\infty}\mathbb E_0[f_m(z)f_m(w)]
                  =\mathcal E_0 e^{\mathrm i(z-w)\cdot x}.
 \quad}                                                             \tag{1}
$$
$x$ 表示各点第一坐标。尤其对实表 $v$ 和 $u$，
$$
  \mathcal E_0 e^{2u\cdot x}
          =\lim_m a_m^{-|\Lambda|}
                \mathbb E_0 |\det(U+\mathrm i(B+V))|^2 ,
                                                                    \tag{2}
$$
$V$ 是 $v$ 的槽提升。以上所有极限在固定有限图上成立。

令 $g_{ab,m}$ 为 $B+Z$ 的伴随矩阵元乘 $a_m^{-|\Lambda|/2}$。则
$$
 \boxed{\quad
      \lim_m\mathbb E_0
         \sum_{a:i(a)=i,\ b:i(b)=j}g_{ab,m}(z)g_{ab,m}(w)
           =2\mathcal E_0[y_i y_j e^{\mathrm i(z-w)\cdot x}].
 \quad}                                                              \tag{3}
$$
(1) 和 (3) 均在紧集上一致，可作任意固定次数导数。[两点与磁化读数 (2)](real.md#六个分量)和[实平移上的梯度](translate.md#实平移上的梯度)的相同结论都适用，只要改用本页的基础高斯和归一化。

## 外代数的边项

在[六个二形式](real.md#同时使用左右乘的六个二形式)中，改用每点都相同的号，即
$$
     \Phi_a^p=\tfrac12\eta_a^{\mathsf T}L_p\eta_a,\qquad
     \Phi_a^{3+p}=\tfrac{\mathrm i}2\eta_a^{\mathsf T}R_p\eta_a
                      \qquad(p=1,2,3).
$$
仍有 $\Phi_a^p\Phi_a^q=2\mathbf1_{p=q}\omega_a$，且 $S_i^p=\tfrac12\sum_{a:i(a)=i}\Phi_a^p$。以下 $\tau_1=\cdots=\tau_5=1,\ \tau_6=-1$。取矩阵
$$
                \mathcal A=U L_1+\mathrm i (B+V)R_3.
$$
因为 $R_3$ 反对称而 $B$ 对称，$\mathcal A$ 反对称。左乘 $-L_1$，再按 $L_1,R_3$ 的共同特征空间分块，得到 $U+\mathrm i(B+V)$、$U-\mathrm i(B+V)$ 各两份。因此 $\operatorname{Pf}\mathcal A$ 正是 (2) 中的行列式模平方。正场时可从 $B+V=0$ 连续放大，符号由原有序基确定，随后按多项式恒等式处理任意参数。

对两个不同的槽 $a,b$，方差 $c$ 的 $B_{ab}$ 积分给
$$
      \mathbb E_0\exp\left(\mathrm i B_{ab}
                            \eta_a^{\mathsf T}R_3\eta_b\right)
        =\exp\left(\frac c2\sum_{p=1}^6
                                  \tau_p\Phi_a^p\Phi_b^p\right).
$$
确实，右乘 $R_3$ 所给正交变换的共轭保持三个左乘以及 $R_3$，把另外两个右乘反号。后面三个形式各自的 $\mathrm i$ 在两槽相乘时再给一个负号，所以恰五正一负。系数跟[同一外代数的边积分](real.md#同时使用左右乘的六个二形式)一样。

对同点的所有槽，还要加上对角元带来的 $m(\Phi_a^6)^2$。因为
$\sum_p \tau_p(\Phi_a^p)^2=4(\Phi_a^6)^2$，完整的同点作用就是
$$
                     m\sum_{p=1}^6\tau_p (S_i^p)^2 .
$$
两不同底点间的完整作用是 $2c_{ij}\sum_p\tau_p S_i^p S_j^p$。保留确定性对角表 $v$，得逐点场 $2u_i S_i^1+2v_i S_i^6$。

## 同点极限

对单个底点，取 $\prod_a\omega_a$ 的系数来定义未归一化泛函。给上述同点作用加上 $2\sum_{p=1}^5 l_p S_i^p+2v S_i^6$。以独立标准实高斯向量和标量组成 $g\in\mathbb R^5,k\in\mathbb R$，记 $R=\sqrt{m/2}|g|,\ T=\sqrt{m/2}\,k$，$n=g/|g|$。把同点作用写成高斯的线性指数后，单点最高次为
$$
      A_m(l,v)=\mathbb E
        \left[R^2-T^2+2R\, n\cdot l+2\mathrm iTv+l\cdot l+v^2\right]^m .
                                                                    \tag{4}
$$
这里点积按双线性使用。事实上每个槽的最高次就是六个形式系数的平方和。令 $X=R^2/m,\ Y=T^2/m$，则 $X,Y$ 独立，分别是率一、形状 $5/2,1/2$ 的 Gamma 变量，$n$ 又与之独立。$A_m(0,0)=a_m$ 可由仅有一个底点时的上述 Pfaffian 公式看出。

在 $R\ge |T|$ 事件上，先用 $R^{2m}$ 归一化重权。此时 $X$ 的形状为 $m+5/2$，$Y,n$ 和 $T$ 的号均不变，故 $R/m$ 依概率趋于一。方括号除以 $R^2$ 再取 $m$ 次幂，依概率趋于
$$
                       \exp(-Y+2 n\cdot l).
$$
在补集上改由 $|T|^{2m}$ 重权时，对应的归一常数与前一常数之比为
$$
           \frac{\mathbb E |T|^{2m}}{\mathbb E R^{2m}}
                  =\frac{(1/2)_m}{(5/2)_m}=O(m^{-2}) .
$$
因此后一部分可以略去，需要的可积界如下。

记 $M=\max(R,|T|)$，$L=\sum_p|l_p|+|v|$。方括号模至多 $(M+L)^2$。在 $M\ge m/2$ 上，除去 $M^{2m}$ 后的上界为 $e^{4L}$。在 $M<m/2$ 上，原始未重权期望的模至多 $(m/2+L)^{2m}$，除以 $\mathbb E R^{2m}=m^m(5/2)_m$ 后趋零，因为 $e/4<1$。从而
$$
      \lim_m\frac{A_m(l,v)}{m^m(5/2)_m}
         =\mathbb E e^{-Y}\int_{S^4} e^{2n\cdot l}\,d\sigma(n)
         =\frac1{\sqrt2}\int_{S^4} e^{2n\cdot l}\,d\sigma(n).
$$
取零参数得到 (1) 中 $a_m$ 的渐近。以 $a_m$ 归一便得到单点球面极限。

还要控制各阶单点矩以便恢复边作用。逐系数取模后，(4) 由 $\mathbb E(M+L)^{2m}$ 的相应非负系数支配。对 $0\le k\le2m$，Hölder 给
$$
        \frac{\mathbb E M^{2m-k}}{a_m}
                \le C\big(\mathbb E M^{2m}\big)^{-k/(2m)}
                \le C(C'/m)^k ,
$$
用了刚才的渐近和 $\mathbb E M^{2m}\le\mathbb E R^{2m}+\mathbb E|T|^{2m}$。故归一化后的单点泛函在次数 $k$ 的任意单项式上模至多为 $C(C'')^k$，次数超过 $2m$ 时为零。这也给紧集上的一致收敛及逐次导数收敛。

## 恢复边和插入

把普通作用展开成 $S_i^p$ 的单项式，以上界可在每点最多多插入任意固定个单项式后仍绝对支配。由单点极限，任何含第六轴正次数的项都不贡献，其余五轴得到原图。于是 (2) 成立。为得 (3)，在原有 $U,V$ 之上插入第二轴两条腿。[实高斯的场导数](real.md#最高次的值与场导数)中 $S=-\mathrm i L_3$ 的计算不变，因为此时 $-L_1\mathcal A$ 仍在 $S$ 共轭下变成其伴随，且四个块的逆仍有相同的逐元模。故两个第二轴腿仍由右侧的伴随元模方和除以二得到。改成独立复表 $z,w$ 的步骤与[平移核](translate.md#平移核)一样，先在 $z=v-\mathrm i u,\ w=v+\mathrm i u$ 核对，再按多项式恒等式和一致绝对收敛处理。
