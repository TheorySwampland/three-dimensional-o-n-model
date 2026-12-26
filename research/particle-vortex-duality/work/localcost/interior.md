# 两份磁通在相同局部荷下的能量差

**条件引理，研究推导待复核。** 采用[源外能量极限](exterior.md#读法)的任一种 $\Phi_n$，极限为 $\Phi(v)=a_*|v|^{3/2}$。在两份实验中使用相同的 $\Phi_n$。即使两份极小值在所读区都趋于无穷，局部荷相同仍足以传递它们的差。

## 结论

记两份源与最优场为 $\rho_{i,n}, v_{i,n}, Z_{i,n}=\nabla u_{i,n}$，$i=1,2$，极限去掉 $n$。允许预先在一份上作平移、正交变换及反号。假设在某个固定开集 $O$ 上有 $\rho_{1,n}=\rho_{2,n}$，取 $0\le\chi\le1$ 光滑紧支于 $O$，且 $\nabla\chi$ 到两份源支撑均有固定正距离。写
$$
    w=v_1-v_2,\qquad \phi=u_1-u_2,\qquad
              R(v_1\mid v_2)=\Phi(v_1)-\Phi(v_2)-Z_2\cdot w .
$$
则
$$
 \boxed{\quad
    \lim_n\int\chi[\Phi_n(v_{1,n})-\Phi_n(v_{2,n})]
                =\int\chi R(v_1\mid v_2)-\int u_2 w\cdot\nabla\chi .
     \quad}                                                        \tag{1}
$$
右端两项均有限，$u_2$ 的常数任意。这里不把 $\chi Z_2\cdot w$ 单独作为普通积分。右端的定义在一般有限测度极限下也成立，且在两份源保持局部相同、固定正余量及总变差上界时，对其弱星收敛连续。

## 局部相对功

在 $O$ 中 $\operatorname{div}w=0$，$\nabla\phi=Z_1-Z_2$。有
$$
          \int\chi\, w\cdot\nabla\phi
                                 =-\int\phi\, w\cdot\nabla\chi .   \tag{2}
$$
左边被积项非负，虽只知道 $w\in L^{3/2,\infty}$、$\nabla\phi\in L^{3,\infty}$，仍可由[截断势 (4)](endpoint.md#截断势)证明 (2)。先以全局延拓 $\phi^M$ 乘 $\chi$ 作测试，将坏集 $E_M$ 上的积分移到右边，费用至多 $K M|E_M|^{1/3}\le K'$。这里 $\phi^M$ 可取到在几乎每个好点等于 $\phi$。它在任意有界集的 $L^4$ 中趋于 $\phi$，因为梯度共同有弱三次界，且在坏集外一致。具体地在给定球上梯度的 $L^2$ 差趋零，由 (3) 型的[局部积分估计](endpoint.md#截断势)和 $M^2|E_M|\to0$，再用好集上的零值固定均值。因此 $\nabla\chi$ 项趋于所示右边。Fatou 和[单调性 (5)](endpoint.md#统一弱界下的唯一性)给
$$
     \int\chi\,(|Z_1|+|Z_2|)|\nabla\phi|^2<\infty .
$$
可在 $O$ 内任一稍大的紧集先取另一非负切口验证同一结论，因为右边只要局部 $L^4$ 的势和 $L^{4/3}$ 通量。故 $\nabla\phi\in L^3_{\rm loc}(O)$。再以 $\eta\phi$ 作全域截断势的原函数，$\eta$ 光滑紧支于 $O$，在 $\operatorname{supp}\chi$ 邻域为一。此时 $\nabla(\eta\phi)\in L^3$，相应的 $M^3|E_M|\to0$。第二次测试的坏集费用便趋零，得到 (2)。特别
$$
                  0\le R(v_1\mid v_2)\le w\cdot\nabla\phi
$$
在此处给出切口内的可积性。

## 传递到极限

在固定 $n$ 时两份源均光滑，按全域中的对偶指数或局部 $L^2$ 正则性，有
$$
 \begin{aligned}
       \int\chi\, w_n\cdot(Z_{1,n}-Z_{2,n})
                      &=-\int\phi_n w_n\cdot\nabla\chi,\\
       \int\chi\, w_n\cdot Z_{2,n}&=-\int u_{2,n} w_n\cdot\nabla\chi .
 \end{aligned}
$$
右边由[源外的强收敛](exterior.md#无源球和环带)均趋于相应的限场配对。第一式左边非负，按 (2) 有积分收敛，且局部依测度收敛。因此
$$
          \chi\,w_n\cdot(Z_{1,n}-Z_{2,n})
                            \longrightarrow\chi\,w\cdot\nabla\phi
                          \qquad\text{于 }L^1.
$$
将 $\Phi_n(v_{1,n})-\Phi_n(v_{2,n})$ 中的切平面移出，剩余的切口项非负，至多为上一式左边，且依测度趋于 $\chi R(v_1\mid v_2)$。故也有 $L^1$ 收敛，再加回第二式的边界配对即得 (1)。两侧不等式只用 $\Phi_n$ 凸可微，未要求 Hessian 正下界。

对一般弱星变化的有限测度，若两份源在固定邻域一致，则先按 (2) 用临界场定义 (1) 的右边。变化的源列有[临界方程稳定性](endpoint.md#结论)，其梯度共同弱三次，故势在每个紧集强 $L^4$ 收敛，同样可对 (2) 用上述非负积分论证。这样直接得到右边的连续性。对收敛的切口只须保持共同支撑余量，局部非负积分的证明可以使用一只固定的更大切口。
