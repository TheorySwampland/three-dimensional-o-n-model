# 有熵的二值标签与少数局部幺正操作的秩

**有限维估计，研究推导待复核。** 设 $\Omega$ 是任意 Hilbert 空间的单位向量，$V_1,\ldots,V_n$ 是相互交换的幺正算子。在它们的共同谱空间上按 $\Omega$ 取概率，仍以 $V_i$ 表单位圆值随机变量。允许谱中有其它同时可读记录。假设有同一空间中的二值变量 $B_i\in\{-1,1\}$，使
$$
            H(B_1,\ldots,B_n)\ge c_0n,\qquad
             \frac1n\sum_i E|V_i-B_i|^2\le\eta .                    \tag{1}
$$
$H$ 为 Shannon 熵，均用自然对数。选 $\eta$ 充分小，只依赖 $c_0>0$。令 $1\le k\le n/4$，$p=k/n$，对全部子集 $S$ 写
$$
           a_S=p^{|S|}(1-p)^{n-|S|},\qquad
           u_S=\prod_{i\in S}V_i\,\Omega .
$$
这里的乘积先作算子再作用在 $\Omega$ 上。若正交投影 $P$ 满足
$$
                  \sum_S a_S\|(1-P)u_S\|^2\le\epsilon_0,            \tag{2}
$$
则
$$
          \boxed{\qquad
            \log\operatorname{rank}P\ge c_1 k\log(en/k)-C_1 .
          \qquad}                                                  \tag{3}
$$
常数和 $\epsilon_0>0$ 只依赖 $c_0$。关键是保留稀少操作给出的 $\log(n/k)$。只估最小的几个大特征值会丢掉这个因子。

## 子集矩阵的熵

取 $W e_S=\sqrt{a_S}u_S$，$R=W^*W$，迹为一。除去取复共轭的惯例，$R$ 是对如下随机单位向量取纯态平均，
$$
             \xi(V)=\bigotimes_{i=1}^n
                         \left(\sqrt{1-p},\sqrt p\,V_i\right).
$$
写 $S_{\rm v}(\rho)=-\operatorname{Tr}(\rho\log\rho)$，$R\mid F$ 表按有限记录 $F$ 的每个取值条件平均，熵外再按记录取期望。依次读出 $B_1,\ldots,B_n$，熵的总减量不超过 $S_{\rm v}(R)$。每步熵减至少为只保留第 $i$ 个二阶因子的熵减。因此
$$
   S_{\rm v}(R)\ge
      \sum_i E\big[
        S_{\rm v}(\rho(E[V_i\mid B_{<i}]))-
        S_{\rm v}(\rho(E[V_i\mid B_{\le i}]))\big],\qquad
   \rho(z)=
   \begin{pmatrix}
      1-p & \sqrt{p(1-p)}\,\bar z\\
      \sqrt{p(1-p)}\,z & p
   \end{pmatrix}.                                                   \tag{4}
$$
这一步只使用有限维的部分迹单调性，证明见下节。

令 $u=1-|z|^2$。小特征值 $\lambda$ 在 $[0,p]$，且
$\lambda(1-\lambda)=p(1-p)u$，故
$$
        c p u\log(e/p)\le S_{\rm v}(\rho(z))
                               \le C p u\log(e/(p u)).
$$
记 $h_2(t)=-t\log t-(1-t)\log(1-t)$。由 $h_2(t)\le C\sqrt{t(1-t)}$ 和熵的链式法则，
$$
         \sum_i E\operatorname{Var}(B_i\mid B_{<i})\ge c c_0^2 n .
$$
投影到条件均值是二阶空间的收缩，故在 $\eta$ 充分小时，换成 $V_i$ 的条件方差和仍至少 $c' c_0^2n$。而给定 $B_{\le i}$ 后，各 $B_i$ 已知，剩余方差和至多 $\eta n$。用凹函数 $u\log(e/(pu))$ 对后一项平均，代入 (4)，得
$$
                        S_{\rm v}(R)\ge c_2 k\log(e/p) .           \tag{5}
$$

## 部分迹的单调性

给出 (4) 的矩阵论依据。记 $D(A\Vert B)=\operatorname{Tr}A(\log A-\log B)$，对正定密度先取部分迹 $A_1,B_1$。在 Hilbert–Schmidt 空间取正算子 $T(X)=BXA^{-1}$，则
$$
          D(A\Vert B)=(A^{1/2},-\log(T)\,A^{1/2}).
$$
等距映射 $J(X)=(XA_1^{-1/2}\otimes1)A^{1/2}$ 满足
$J(A_1^{1/2})=A^{1/2}$、$J^*TJ(X)=B_1X A_1^{-1}$。因对每个 $s>0$ 有
$(J^*TJ+s)^{-1}\le J^*(T+s)^{-1}J$，例如用逆二次型的变分式限制试探向量即可，积分得到 $-\log(J^*TJ)\le J^*(-\log T)J$。这证明 $D(A_1\Vert B_1)\le D(A\Vert B)$。每步熵减为各条件密度相对其平均的相对熵均值，故取部分迹后不增。奇异情形在全部密度中混入同一份小量的完全混合态，最后用熵连续性即得。

## 低权子集的截断

若只按 (2) 直接截断 $2^n$ 维矩阵，余项熵可能太大。先以 $Q$ 留下 $|S|\le A k$ 的坐标，$A$ 是大常数。由二项分布的尾界，
$$
         \sum_{|S|>Ak} a_S\log(1/a_S)\le
                                  \delta_A k\log(e/p),
                     \qquad\delta_A\longrightarrow0.
$$
确实 $\log(1/a_S)\le |S|\log(1/p)+2k$，而对 $B\sim{\rm Bin}(n,p)$，
$E e^B\le e^{(e-1)k}$、$E B e^B\le e k e^{(e-1)k}$。把 $R$ 对 $Q,1-Q$ 去掉交叉块，再把后一块取对角，熵不减。可由两次幺正平均和熵的凹性看出，凹性也由上节取总迹得相对熵非负。因此选固定 $A$ 后，
$$
        S_{\rm v}(QRQ)\ge(c_2/2)k\log(e/p),\qquad
                   \log\operatorname{rank}Q\le C_A k\log(e/p).
$$
对迹小于一的块仍按同一 $-x\log x$ 求和。令 $d=\operatorname{rank}P$，可设有限。按 (2)，$WQ$ 的平方奇异值在前 $d$ 项后的和至多 $\epsilon_0$，因为秩至多 $d$ 的 $PWQ$ 给出这个平方误差。前 $d$ 项的熵至多 $\log d+1$，尾项的熵至多 $\epsilon_0\log\operatorname{rank}Q+1$，直接对各组均分质量。取 $\epsilon_0$ 充分小即得 (3)。
