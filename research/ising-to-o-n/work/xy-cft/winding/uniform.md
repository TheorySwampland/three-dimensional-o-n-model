# 对真整面的预测允许按公开计划选择测试

**条件引理，研究推导待复核。** 取三维最近邻 $\beta_\chi$ 全格零场自由 XY 及标准柱曲率上界 H。$M$ 为时间零面真角，$X$ 是固定直径与间隔比的负侧立方体或长方体的真角，允许另取子表。计划 $\pi$ 独立于自旋，给定计划后从整个非负侧作一个报告 $Z_\pi$，可用独立私有数。报告的横向直径可以很大；所用常数只按 $X$ 与 $M$ 的几何计。

## 结论

给定任意一类 $X$ 上取值在 $[-1,1]$ 的实测试 $\mathcal F$，写
$$
       h_F=E[F\mid M],\qquad
       D_\pi(F)=\|h_F-E[F\mid Z_\pi,\pi]\|_2^2 ,
$$
右侧范数在固定 $\pi$ 下取。则
$$
  \boxed{\qquad
      \sup_{F\in\mathcal F}E_\pi D_\pi(F)\le e
             \quad\Longrightarrow\quad
      E_\pi\sup_{F\in\mathcal F} D_\pi(F)\le C e^{1/3}.
       \qquad}                                                     \tag{1}
$$
若有概率至少 $c$ 的计划满足另一个复杂度限制，便有一张这样的确定计划，对全部测试同时满足 $D_\pi(F)\le C' e^{1/3}/c$。不要求测试数有限。

## 在输出空间选择截断

由[真面分隔](../../ising-ii/plane.md)，有作用在 $\mathcal H=L^2(M)$ 上的正压缩 $B_\pi$，使
$$
                    D_\pi(F)=\langle h_F,B_\pi h_F\rangle .
$$
即取 $1-A_\pi^* A_\pi$，其中 $A_\pi$ 为从 $M$ 到报告的条件期望。由[真实半空间的平方可积参考 (1)](../entropy/rank.md#真实半空间上的有限维近似)，有一份 $X$ 上的概率 $Q$，使 $F\mapsto h_F$ 从 $L^2(Q)$ 到 $\mathcal H$ 的 Hilbert–Schmidt 范数一致有界。记该算子为 $K$。这里没有要求 $X$ 的原边缘对 $Q$ 有反向密度下界。$|F|\le1$ 保证 $\|F\|_{2,Q}\le1$。

所有上确界可先在 $L^2(Q)$ 中取一个可数稠密子表，再取任意精度的可测近极大选择 $F_\pi$，因为 $D_\pi$ 对这个范数一致连续。单个读数的预测平方可由报告的有限分箱递增逼近，故对计划可测。设 $h=h_{F_\pi}$，
$$
          S=E_\pi(h\otimes h),\qquad
          T=E_\pi(F_\pi\otimes F_\pi)
$$
分别在 $\mathcal H$ 和 $L^2(Q)$ 上计算。则 $S=K T K^*$，$\operatorname{Tr}T\le1$，故
$$
             \operatorname{Tr}\sqrt S=\|K\sqrt T\|_{S_1}
                         \le\|K\|_{\rm HS}\|\sqrt T\|_{\rm HS}\le C .
$$
而 $\operatorname{Tr}((E_\pi B_\pi) S)\le e$，因为这里可以对 $F$ 的选择使用一份**独立计划**。

令 $P$ 为 $S$ 在 $[\lambda,\infty)$ 上的谱投影，$\lambda>0$。逐计划有
$$
       \|B_\pi^{1/2}P h\|^2
          \le \operatorname{Tr}(B_\pi P)
          \le \lambda^{-1}\operatorname{Tr}(B_\pi S),
$$
其中用 $\|h\|\le1$。剩余项按真实选择取平均，$E_\pi\|(1-P)h\|^2\le\sqrt\lambda\operatorname{Tr}\sqrt S$。合计至多 $2e/\lambda+C\sqrt\lambda$。取 $\lambda=e^{2/3}$，零误差时送 $\lambda\downarrow0$，再放开近极大精度即得 (1)。
