# 有一枚共同读数就传递整份特征标空间

**研究推导，待复核。** 使用[两份实链的共同内端](identitywall.md)。固定 $\chi$，允许真空荷。设 $X$ 满足该页 (1)，在某个足够大的固定球或固定时间面上
$$
                        Q_\chi x_R(X)\ne0 .
$$
球面和时间面上是否为零等价，因各荷约化真实伸缩和热步。$Z$ 是另一份共同内端，要求
$$
       m(|Z|)+\tilde m(|\tilde Z|)\le C_0,\qquad
                        \delta^\rho H_X H_Z=o(1) .
                                                                    \tag{1}
$$
所用起始 $-k$ 要能同时生成两份程序。则在所有充分大的固定镜距和球半径，
$$
 \boxed{\begin{aligned}
     Q_\chi \eta_s(Z)&=Q_\chi\tilde\eta_s(\tilde Z),\\
             Q_\chi x_R(Z)&=Q_\chi\tilde x_R(\tilde Z).
 \end{aligned}}                                                       \tag{2}
$$
比如 $\delta\le d^{1-o(1)}$，$H_X=d^{-o(1)}$，则 $H_Z\le d^{-\rho+\eta}$ 已足，$\eta>0$ 任意固定。允许 $Z$ 有号，(1) 仍用它的绝对值。

## 任意正热步和面乘子

写 $\xi=\eta_t(X)=\tilde\eta_t(\tilde X)$，$t$ 固定足够大。由[双端比较 (4)–(5)](identitywall.md#双端的估计)，可在两根向量间插入任意有限个有界的磁面片乘子，间隔任选严格正的物理热步。确实只须在该页使用[多段中间带 (2)](beam.md#两个任意内端)，允许中间带的总高度为任意固定有限数。$X$ 与 $Z$ 到中间带最左、最右两面的距离仍为 $t,s$。因而
$$
                 \langle \xi,A(\eta_s(Z)-
                           \tilde\eta_s(\tilde Z))\rangle=0
                                                                    \tag{3}
$$
对所有上述算子积 $A$ 成立。取强极限使部分间距为零，再用线性包和弱闭包。(3) 对
$$
          A\in \mathcal B
           =L^\infty(\lambda)\vee \{e^{-uH}:u>0\}''
$$
均成立，这里的 $\vee$ 取冯诺依曼代数的并生成。

由[磁面乘子的极大交换性](../armmotion/masa.md#结论)和[保持物理时间的乘子 (1)](../fixed/part.md#哪些乘子能保持物理时间)，
$$
        \mathcal B'=L^\infty(\lambda)\cap\{e^{iuH}:u\in\mathbb R\}'
          =\left\{\bigoplus_\beta c_\beta 1_{\mathcal K_\beta}:
                                           \sup |c_\beta|<\infty\right\}.
$$
热步的对易子就是物理实时间群的对易子，因正时间能量的谱演算。于是 $\mathcal B$ 在每条 $\mathcal K_\chi$ 上含所有秩一算子，且可在其余各荷为零。将 (3) 用于这样的 $A$，由 $Q_\chi\xi\ne0$ 得时间面等式。球面等式再用[完整球面展开 (2)](../pairball/radial.md#结论)。全程使用 $\mathcal K$ 中的普通有界算子，并未在实格有限盒上辨认所有原角的条件分布。

对一份 $Z$，可使用不同的共同 $X$ 来分别读出各荷，甚至各自重新取起始 $-k$，只须每次 (1) 成立，且两份程序各自的原格实现不变。特别磁空间总可用 $X=1$，故 $m(|Z|)$ 有共同上盖且 $\delta^\rho H_Z\to0$ 时，两端该读数的整个磁分量相同。
