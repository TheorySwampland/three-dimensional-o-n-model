# 只在上半面取一次磁条件期望

**条件定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$，固定方差单位的磁场聚点、实现格距和自由超滤。取[磁矩形率](rate.md)及[物理矩形率](physical.md)共同的带权压强条件。下面把两种轴向长矩形率之差写成一份相对熵的密度。并不要求磁空间等于全部物理空间，也不要求任一有限矩形的对偶。

## 两个空间的一道半面

记 $j:\mathcal H_{\rm mag}\to\mathcal K_{\rm loc}$ 为保真空的磁嵌入，存在性用[整向量和方窗实现](../fixed/entire.md#闭场与原格代表)。以 $c(X)=j^*Xj$ 表单次压缩。在[物理矩形网](physical.md#两种读数)与[标准磁楔](probe.md#两道楔)上用
$$
                  \mathcal N_a=\mathcal R(\{y>a\}),\qquad
                     V_a=M(\{y>a+|t|\}).
$$
存在正规忠实的幺元保持表示 $\iota_a:V_a\to\mathcal N_a$，有
$$
 \begin{gathered}
               \iota_a(v)j=jv,\qquad c(\mathcal N_a)=V_a,\\
        E_a=\iota_a c:\mathcal N_a\longrightarrow\iota_a V_a
             \quad\text{为保真空的正规忠实条件期望}.                  \tag{1}
 \end{gathered}
$$
各式适用于同一坐标法向的平移，以及交换两轴或反射后的版本。

事实上对反侧 $\mathcal R(\{y<a\})$，真空在 $\mathcal K_{\rm loc}$ 上循环。将任一局部压缩平移到充分远的有界矩形中，时间在一小开区间内仍可由[矩形短时包含](../modular/duality.md#收缩和放大)实现于反侧。按[远处制备](../modular/reset.md#真空生成的部分)，以谱锥延拓回全体平移，得到循环性。故 $\Omega$ 对 $\mathcal N_a$ 分离。

对 $V_a$ 中有紧内矩形支撑的任一酉 $v$，由[原格磁酉强实现](../fixed/entire.md)可用该矩形上真实酉同时实现 $v,v^*$ 于磁空间。将这一列压入 $\mathcal K_{\rm loc}$，取限制即得 $\mathcal N_a$ 中的收缩 $T$，满足 $Tj=jv$ 及 $T^*j=jv^*$。由分离性 $T$ 唯一且为酉，因为 $T^*T,TT^*$ 均在真空上作用为恒等。作线性组合就得到这些紧内代数上的相容表示。对任一收缩，其提升仍是收缩，例如可用提升后正算子 $T^*T$ 的谱投影，在 $(1,\infty)$ 上该投影消去真空，故为零。

有界强星收敛的一张表在提升后也强星收敛，因在稠密集 $\mathcal N_a'\Omega$ 上有
$$
                  T B\Omega=Bjv\Omega_{\rm mag}.
$$
由紧内代数的有界强星稠密性得到正规表示 $\iota_a$。反侧有同样的表示，故 $c(X)$ 对任一 $X\in\mathcal N_a$ 都与反楔的磁代数交换。由[真磁楔对偶](../fixed/edge.md#标准楔)得到 $c(X)\in V_a$。于是 (1) 的映射保单位、正规、完全正，固定 $\iota_a V_a$，两边乘 $\iota_a V_a$ 中的算子也可移进压缩。它保持真空且真空在 $\mathcal N_a$ 上忠实。该证明未使用物理大空间中的楔对偶。

若 $b>a$，由同一真空上的唯一性，$\iota_b=\iota_a|_{V_b}$，从而 $E_b=E_a|_{\mathcal N_b}$。

## 信息的精确差

仍记 $F=(0,L)\times(-D,0)$，$a>0$。对每份有限输出 $\Phi:M_k\to\mathcal R(F)$，在 $M_k\bar\otimes\mathcal N_a$ 上写联合正规态
$$
         \rho_{\Phi,a}(Z\otimes Y)=\langle\Omega,\Phi(Z)Y\Omega\rangle .
$$
定义
$$
        r_a(\Phi)=D\!\left(\rho_{\Phi,a}\ \middle\Vert
             \rho_{\Phi,a}\circ(\mathrm{id}\otimes E_a)\right).
$$
有
$$
 \boxed{\qquad
             I(\Phi:\mathcal N_a)=I(c\Phi:V_a)+r_a(\Phi).
       \qquad}                                                       \tag{2}
$$
确实乘积参考 $\rho_\Phi\otimes\omega|_{\mathcal N_a}$ 受 $\mathrm{id}\otimes E_a$ 保持，应用 [Araki 相对熵的条件期望链式公式](https://arxiv.org/pdf/2511.21852#page=33) 即得。非忠实的有限输出也适用，见[条件期望分解 (21)](https://arxiv.org/pdf/2611.21549#page=14)。在子代数上的联合态恰由 $c\Phi,V_a$ 读取，因为 $\iota_a(v)j=jv$。等式三项均有限，$0\le r_a(\Phi)\le 2\log k$。

$r_a(\Phi)$ 随 $\Phi$ 的后处理不增，因为该处理与另一侧期望交换，对相对熵应用数据处理即可。又 $r_a(\Phi)$ 随 $a$ 不增，因为上节给出了期望的嵌套相容性。对固定输出维数，若 $\Phi$ 逐个矩阵单位强星收敛，$r_a(\Phi)$ 也收敛。这一步可以直接用 (2) 的两项及[一侧有限输出连续性](../fixed/matrix.md#一边读数的互信息)，在第二项用 $\iota_a V_a$ 作固定对侧。

定义
$$
 \begin{aligned}
    U_{\rm p}&=\sup_\Phi I(\Phi:\mathcal N_a),&
    U_{\rm m}&=\sup_\Phi I(c\Phi:V_a),&
    T&=\sup_\Phi r_a(\Phi).
 \end{aligned}
$$
三项均取 $F$ 内所有有限物理读数。则对每个给定的 $D,L,a$，
$$
                         U_{\rm p}=U_{\rm m}+T .                    \tag{3}
$$
上界由 (2) 直接得到。反向取 $U_{\rm m},T$ 各一份近最优读数。用[物理矩形的公共输出](physical.md#物理矩形中的有限逼近)使两份读数都由同一张有限读数经各自后处理逼近。用后处理单调及刚才的连续性分别下界住 (2) 中两项，即得所需下界。$U_{\rm p}$ 的有限性可由[复制到物理半面](physical.md#只测一张物理半面)得到，固定短长度可先放大矩形。

## 长矩形上只剩熵率

在任意固定 $B>0$ 下有
$$
   \boxed{\quad
        Z_{\rm p}(a)-Z(a)=
           \lim_{\substack{D,L\to\infty\\D/L\le B}}
                 \frac1L\sup_{\Phi:M_k\to\mathcal R(F)} r_a(\Phi)
                    \ \ge0 .
       \quad}                                                       \tag{4}
$$
特别是两率的差为关于间隙的**递减**连续函数。

事实上 $U_{\rm p}/L\to Z_{\rm p}(a)$ 已由[物理半面式 (3)](physical.md#只测一张物理半面)给出。又 $U_{\rm m}\ge J_{\rm mag}(D,L,a)$，因为紧内磁矩形读数可由同一矩形的物理读数提升，且上侧的对应用整楔。要作上界，对每个 $\Phi$ 令 $\phi=c\Phi$。由反向三个半面的相应提升，$\phi$ 落在[三楔交](probe.md#两道楔)内。故将左边界移至 $-\lambda L$ 后，单边试验给出
$$
              I(c\Phi:V_a)
                 \le (1+\lambda)L Z(a)+ I(c\Phi:X_{-\lambda L}^-).
$$
最后一项可用同一物理读数和[左半面的提升](#两个空间的一道半面)读取。按[有限输出逼近和真外部估计](physical.md#存在性与连续性)，在 $D/L\le B,\ L\ge2/\lambda$ 时至多 $C_{B,\lambda}L^\sigma$。只需取左侧任意紧内有限输出，实际格点读数落在距第一侧至少 $\lambda L/2$ 的真外部。这给 $U_{\rm m}/L\to Z(a)$，代入 (3) 即得 (4)。递减性来自 $r_a$ 的递减性，连续性来自两率各自的凸性。

## 足够的一侧支配

所以要在某个 $a$ 上有 $Z_{\rm p}(a)=Z(a)$，只要沿一列 $D,L\to\infty,\ D/L\le B$ 有
$$
           \rho_{\Phi,a}\le K_{D,L}
                 \rho_{\Phi,a}\circ(\mathrm{id}\otimes E_a),
           \qquad \log K_{D,L}=o(L)                                 \tag{5}
$$
对该矩形内的有限输出同时成立。此时 $r_a(\Phi)\le\log K_{D,L}$。例如若 $E_a-\kappa\,\mathrm{id}$ 完全正，$\kappa>0$，则 $K_{D,L}=\kappa^{-1}$ 足够。特别是有限群的平均期望允许非平凡余部，取 $\kappa$ 为群阶的倒数即可。这里并未证明 XY 的期望由这样的群给出。

(4) 比逐向量要求磁投影以外的作用消失要弱。要把[周期延拓的负项](period.md#条件及结论)恢复为同一份原格预算，仍有两步。一是使 (4) 的右边为零，二是将这里先送格距的坐标轴量子率与原来的均角条带缺额比较。(5) 是第一步的一个充分条件。
