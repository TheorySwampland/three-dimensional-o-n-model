# 乘积检验何时足以处理任意联合收缩

**研究推导，待复核。** 取[多片分离的真实磁场比较](../action/common.md)所用的真自由平面。下述引理只要求对稠密的有界制备逐精度逼近有限秩，无需任何增长率。它处理两个困难。一是将原来对乘积的交换推广到整块上的联合算子。二是让有限秩条件只在容易作欧氏比较的制备上检验，不必对实时间磁酉作用后的向量重新验证。

## 有限表条件

固定 $p$，设格点空间为
$$
            \mathcal H_a=H_{1,a}\otimes\cdots\otimes H_{p,a}
                                \otimes K_a .
$$
各因子为可分 Hilbert 空间，允许无穷维。设 $j:\mathcal H\to[\mathcal H_a]$ 为沿一超滤的等距嵌入，用 $[\ ]$ 记 Hilbert 超积。给定 von Neumann 代数 $\mathcal A$ 作用于 $\mathcal H$。假设对每份乘积收缩都有
$$
      j^*[X_{1,a}\otimes\cdots\otimes X_{p,a}\otimes1]j
                                  \in\mathcal A'.                    \tag{1}
$$
再取 $\mathcal H$ 中复线性张成稠密的制备表 $\mathcal D$。对任意 $u,v\in\mathcal D$，在 $ju=[u_a],jv=[v_a]$ 上记
$$
              \rho_a(u,v)=\operatorname{Tr}_{K_a}|v_a\rangle\langle u_a|.
$$
假设对每个 $\epsilon>0$ 有有限的 $N,C$ 及各侧迹类矩阵，满足
$$
  \lim_{\mathcal U}
  \left\|\rho_a(u,v)-\sum_{\ell=1}^N
                         r_{1,a,\ell}\otimes\cdots\otimes r_{p,a,\ell}
  \right\|_1\le\epsilon,\qquad \|r_{i,a,\ell}\|_1\le C.                \tag{2}
$$
$N,C$ 可任意依赖 $u,v,\epsilon$，各矩阵本身无需有有限秩。则对 $H_a^0=\bigotimes_i H_{i,a}$ 上**任意**收缩 $Y_a$，
$$
                  \boxed{\quad j^*[Y_a\otimes1]j\in\mathcal A'.\quad} \tag{3}
$$
更强地，给定 $Y_a$，可在同一个算子范数单位球内，用各格距上有界份数的乘积和的压缩弱逼近 (3) 中的算子。份数和各项因子的界允许依赖所测有限向量表和弱逼近精度。

## 左右作用的交换子

设 $L_a$ 是任一列可分 Hilbert 空间，$\mathcal V=[S_2(L_a)]$ 是 Hilbert–Schmidt 空间的超积。以 $\mathcal M,\mathcal N$ 记所有一致有界矩阵列左作用、右作用分别生成的 von Neumann 代数，则
$$
                           \mathcal N'=\mathcal M.                  \tag{4}
$$
事实上只须考虑 $\mathcal N'$ 内一枚酉 $V$。任取有限个 $\xi_i=[\xi_{i,a}]$，写 $V\xi_i=[\eta_{i,a}]$。所有右乘测试的矩阵元相等。由于每个格距上可以取迹范数的见证，
$$
       \lim_{\mathcal U}
       \|\xi_{i,a}^*\xi_{j,a}-\eta_{i,a}^*\eta_{j,a}\|_1=0
                     \qquad(\text{每对 }i,j).
$$
并入有限标号，按[同时纯化](../action/recovery.md#同时搬动一组向量)得到 $L_a$ 上的酉列，左乘后把整个有限表同时送到相应的 $\eta_i$。有无核或左右维数不等均不影响所需的近似重叠。故 $V$ 属于左乘列的强闭包，得 (4)。此处不能只在事先指定的某个向量态内取超积。

## 先压缩再提升

取 $\mathcal V_i=[S_2(H_{i,a})]$，$\mathcal V=[S_2(H_a^0)]$。由单张量内积的乘法，有自然等距嵌入
$$
               J:\bigotimes_i\mathcal V_i\longrightarrow\mathcal V .
$$
其像约化全部左乘积和右乘积。令 $\mathcal P$ 为在**整个** $\mathcal V$ 上由左乘积列生成的 von Neumann 代数，$\mathcal M_i,\mathcal N_i$ 为 (4) 的各侧版本。压缩
$$
          \pi(Z)=J^*ZJ:\mathcal P\to\bar\bigotimes_i\mathcal M_i
$$
是满的正规星同态。满性来自正规表示的像为 von Neumann 代数，并且各侧生成元都在像内。

令 $L_Y$ 表示任意联合收缩列 $Y_a$ 在 $\mathcal V$ 上的左乘。虽然它未必约化 $J$ 的像，压缩 $J^*L_YJ$ 仍与每侧的全部右乘列对易。由空间张量积交换子公式和 (4)，
$$
       J^*L_YJ\ \in\
           \left(\bar\bigotimes_i\mathcal N_i\right)'
                     =\bar\bigotimes_i\mathcal M_i .
$$
故有 $Z\in\mathcal P$，$\|Z\|\le1$，使 $\pi(Z)=J^*L_YJ$。确实，正规星同态的核由中心投影生成，在补投影上等距。此处的提升使后面可在整个 $\mathcal V$ 上保持范数，不假定有限张量和在压缩前后的范数相等。

对任意迹范数一致有界的 $\rho_a$，写 $\rho_a=b_a c_a^*$，令两份 Hilbert–Schmidt 范数均为 $\|\rho_a\|_1^{1/2}$。在全部左乘列生成的 von Neumann 代数上，它给出正规泛函
$$
                    f_\rho(X)=\langle[c_a],X[b_a]\rangle,\qquad
                    \|f_\rho\|\le\lim_{\mathcal U}\|\rho_a\|_1 .
$$
泛函不依赖具体分解，因为在左乘列上恒为相应的迹配对，且这些列弱稠密。它对 $\rho$ 线性。若 $\rho_a$ 为各侧迹类的单张量，可取 $b_a,c_a$ 均为单张量，故 $f_\rho(L_Y)=f_\rho(Z)$。在 (2) 中先用此式于每一项，再由范数界令 $\epsilon$ 趋零，得到
$$
                 f_{\rho(u,v)}(L_Y)=f_{\rho(u,v)}(Z)
                    \qquad(u,v\in\mathcal D).
$$
由 $\|\rho_a(u,v)\|_1\le\|u_a\|\|v_a\|$ 及线性，两侧定义的有界型相同于整个 $\mathcal H$。

最后由 Kaplansky 稠密定理，在 $\mathcal V$ 上以单位球内的左乘积有限和逼近 $Z$。这里可以先用生成的范数闭代数，再在范数中取有限和并作任意小的缩放。每份有限和在 $\mathcal V$ 上的范数就是对应联合算子范数的超极限。逐格归一至多改变超积中的零列。由 (1) 及正规泛函的弱连续性得到 (3)。

## 在真平面上使用

若 $\mathcal A=M(O_I)$，$O_I$ 为[矩形内部的双锥](../action/common.md#结论)，(1) 已由该页对固定物理支撑、可用正宽条带逐次分离的有限组量子块取得。(2) 只须在这些块的真实有限因子上验证。可以把制备全部选成距整平面超过任意给定物理高度的正时间有界磁柱函数。事实上严格正时间的磁点词在任一这样的远区仍张成稠密子空间，取光滑窗逼近，再用[磁矩上盖](../../os/cluster.md)作固定高度截断即可。截断后的准备的反射 Gram 矩阵有极限。若穿过的经典盒还包括别处的磁读数，可先选更远的正时间区域。上述定理允许每个精度的截断高度互不关联，尤其无需对磁酉的格点实现作任何张量秩假设。
