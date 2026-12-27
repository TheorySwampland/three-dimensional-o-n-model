# 只为三槽可见的局部变化计费

**研究推导，待复核。** 在[一次不变的变化](../selection/lift.md#允许的变化)中令 $u=V\Omega$ 是所选一槽的等距真空向量，$M$ 为其片代数。$\mathcal K$ 是原辅助空间，含完整输出。另两个槽的读数固定。设 $b$ 满足
$$
       \operatorname{Re}\langle b,(1\otimes R)u\rangle=0
                                    \qquad(R=R^*\in M').
$$
这里可以直接取[局部磁门的变化](variable.md#一枚校正磁场的图界)。记 $\rho$ 为联合态，$\dot\rho_b$ 为只变更本槽所得的实际矩阵一次项。取下列两个实线性空间，
$$
       {\cal S}=\overline{\{(1\otimes R)u:R=R^*\in M'\}},\qquad
       {\cal L}=\{i(H\otimes1)u:H=H^*\in{\cal B}(\mathcal K)\}.
$$
两者关于实内积正交，第二个空间有限维。对联合输出上自伴 $T$，令 $\mathcal R(T)$ 为只把另两槽拉回得到的算子，取值在 $\mathcal B(\mathcal K)\bar\otimes M'$。令
$$
  {\cal T}=\{T=T^*: \mathcal R(T)u\perp_{\mathbb R}{\cal L}\},\qquad
  d(T)=\operatorname{dist}(\mathcal R(T)u,{\cal S}).
$$

## 有限维的一份商

定义
$$
      \boxed{\quad
           z(b)=\sup_{T\in{\cal T},\ d(T)>0}
                         \frac{|\operatorname{Tr}(T\dot\rho_b)|}{2d(T)} .
          \quad}                                                    \tag{1}
$$
空上确界取零。$z(b)$ 恰好是下列向量的最小范数，
$$
              \tilde b\perp_{\mathbb R}{\cal S},\qquad
       \dot\rho_{\tilde b}-\dot\rho_b=i[H\otimes1,\rho]
                        \text{ 对某个本槽自伴矩阵 }H .
$$
确实 $\operatorname{Tr}(T\dot\rho_b)=2\operatorname{Re}
\langle b,\mathcal R(T)u\rangle$，$\mathcal T$ 正是消掉全部本槽酉共轭切向的线性空间。因此等价约束为 $\tilde b\perp{\cal S}$ 且保留 $b$ 在
$(1-P_{\cal S})\mathcal R(\mathcal T)u$ 上的实投影。这后一空间有限维，故最小值由投影取得，且等于 (1)。

三槽条件信息对本槽酉共轭不变，故可以在[补片变化上界 (2)](../selection/lift.md#允许的变化)中直接用 $\tilde b$。特别，设原端精度为 $\epsilon$、给定端精度为 $\epsilon/(1+\log d_X)$，$d_X,d_Y$ 为两测量端的矩阵阶数。任一槽的局部变化有
$$
      |\partial C(\dot\rho_b)|\le C_0
              \sqrt{\epsilon\,[1+\mathcal C+\log(d_Xd_Y/\epsilon)]}
                                                     \ z(b).       \tag{2}
$$
这里 $\mathcal C$ 是完整目标值。对变化分支在另一测量端取两倍熵上盖即可。若给定端也只取精度 $\epsilon$，同一式仍成立。把[三端等精度的证明](compatible.md#直接比较)中 $B$ 换成 $2\log(d_Xd_Y)+1$，所有分支均有效。特别无需知道改后的 $\tilde b$ 是否在有限能量域。

## 用到哪些读数

在 (1) 中只在有限个联合输出矩阵上取线性组合。二次型 $d(T)^2$ 由 $\mathcal R(T)u$ 的 Gram 表和补片投影后的 Gram 表决定。后者可用 $M'$ 自伴元作用 $u$ 的任一实稠密列表逐次投影取得。任一额外自由的本槽酉变化都已消掉。若 $b$ 还含有作用在未读物理系统上的 $i(1\otimes K)u$，$K=K^*\in M$，它与全部 $\mathcal R(T)$ 对易并保持 $\mathcal S$ 方向上的一次不变，故也不影响 (1)。这里没有声称 $z(b)$ 自动小，也未将整个对易子换成两个有限的检测端。
