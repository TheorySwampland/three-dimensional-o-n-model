# 二元微扰给出信息增量的严格性

**研究推导，待复核。** 以下结论适用于任意 Hilbert 空间上一族对易端。记 $\Omega$ 为单位向量，$\omega$ 为其向量态。给定冯诺依曼代数 $Q\subset L$ 和 $X\subset L'$，称
$$
       c(Q,L;X)=\sup_{\Phi:M_d\to X}
                       \bigl[I(\Phi:L)-I(\Phi:Q)\bigr]
$$
为该包含在 $X$ 上的增量。取全部有限维保幺完全正映射，见[共同开口](opening.md#一条收敛引理)。这一定义允许任一端不是因子。

若 $\Omega$ 对 $Q$、$X$ 均循环，则
$$
                      \boxed{\qquad c(Q,L;X)=0\implies Q=L.\qquad} \tag{1}
$$
实际只要每个二元交换读数的互信息在 $Q,L$ 相同即可。这里不需要 $X$ 的有限矩阵逼近。对照 [Ising 的严格性声明](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Conformal/Strict/Result.lean#L45)。

固定 $Y=Y^*\in X$，$\omega(Y)=0$，$\|Y\|\le1$。对 $0<\epsilon<1$ 在 $X$ 中取两份效应 $(1\pm\epsilon Y)/2$，读数把非对角矩阵单位送到零。两份后验态分别为 $\omega\pm\epsilon\eta$，其中 $\eta(A)=\langle Y\Omega,A\Omega\rangle$，$A\in L$。实自伴性及 $-\omega\le\eta\le\omega$ 用到 $Y$ 同 $L$ 对易。由直和的相对熵，互信息为两后验相对原态的相对熵均值。两项各自随 $Q\subset L$ 不减，均有限，故正号项在两个代数上相同。

对任一 $u>0$ 采用[相对熵二次式 (3)](../action/information.md#相对熵二次式)
$$
       Q_u^A(f,g)=\sup_{Z\in A}
             [\,2\operatorname{Re} f(Z)-f(ZZ^*)-u\,g(Z^*Z)\,].
$$
取 $f=\omega+\epsilon\eta,g=\omega$。每个 $u$ 的上确界随代数不减且关于 $u$ 连续，后者由有界凸性。故相对熵相同给 $Q_u^Q(f,g)=Q_u^L(f,g)$ 对所有 $u$ 成立。令 $\lambda=(1+u)^{-1}$，写 $Z=\lambda1+\epsilon B$。逐项展开，有
$$
 \frac{Q_u^A(f,g)-\lambda}{\epsilon^2}=
  \sup_{B\in A}\left[
      2(1-\lambda)\operatorname{Re}\langle Y\Omega,B\Omega\rangle
     -\|B^*\Omega\|^2-u\|B\Omega\|^2-\epsilon\eta(BB^*)\right].
$$
末项由 $\epsilon\|B^*\Omega\|^2$ 上盖其绝对值。将整个正二次型分别乘以 $1\pm\epsilon$，两份上确界只差相应的倒数倍率。故可在上确界内令 $\epsilon=0$。

由于 $\Omega$ 对 $A=Q,L$ 循环分离，写 $S_A,\Delta_A$ 为 Tomita 闭算子和模算子。$B\Omega$ 是 $S_A$ 的图核心，且 $\|B^*\Omega\|^2=\|\Delta_A^{1/2}B\Omega\|^2$。配方给上式极限为
$$
           (1-\lambda)^2
               \langle Y\Omega,(u+\Delta_A)^{-1}Y\Omega\rangle .
$$
又 $S_Q\subset S_L$，故两预解式的差 $(u+\Delta_L)^{-1}-(u+\Delta_Q)^{-1}$ 为正，可由同一极值式看出。该差消去每个 $Y\Omega$，还消去 $\Omega$，由 $X\Omega$ 稠密必为零。因此 $\Delta_L=\Delta_Q$。两个 Tomita 算子定义域相同且有包含，故相等，模共轭同为 $J$。于是 $Q=JQ'J\supset JL'J=L$，得 (1)。
