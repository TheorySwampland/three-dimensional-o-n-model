# 保球运动和换单位共用一组调和入口测试

**研究推导，待复核。** 取[单位加倍的极小系](../fixed/station.md#结论)的 $c=0$ 分支。在同一三次正底荷 $\mathcal K_\beta=L^2(q)$ 上用
$$
    h^\omega=Y_\infty^\omega,\qquad
    \xi_a^\omega=e^{-C}L_{1/a}h^\omega,\qquad
    v>0,\qquad d\mu=v^2dq .
$$
全部符号及 $a$ 的约定见[未归一的低次矩](../fixed/power.md#结论)。$\mathsf G=SO_0(3,1)$ 为保球群，在此荷有正酉作用 $U_g$。所有正算子和积分都允许在非负输入上先作递增截断。

## 同时可用的线性估计

有一份非负 $k\in L^2(q)$，对每个整数 $m\ge1$ 都有常数 $C_m$，使一切充分大的整数 $n$ 都有
$$
  \boxed{\quad
      \sup_{\omega,\ a>0,\ g\in\mathsf G}
      \int (v-2^{-mn}k)_+\, U_g\xi_a^\omega\,dq
                                 \le C_m\,2^{3n}.
      \quad}                                                       \tag{1}
$$
此处测试不随 $\omega,a,g$ 改变。因此将 $U_g\xi_a^\omega$ 换成它们的任何可测概率混合 $X$ 时，仍有
$$
              \int (X/v)^p\,d\mu\le C_p\quad(0<p<1),\qquad
                  X<\infty\quad q\text{ 几乎处处}.                  \tag{2}
$$
这一步在混合后才取小于一的幂，单用各份的低次矩不能从 Jensen 得此上盖。

证明。用[高带相消后的逼近 (4)](../fixed/power.md#在任意物理半径读取一份正近似)及单位加倍，任给 $A>0,\omega$，有 $b=b_{A,\omega,n}$ 满足
$$
            \|b-v\|_2\le C'_m 2^{-mn},\qquad
               \int |b|\xi_A^\omega\,dq\le C'_m 2^{3n}.
                                                                    \tag{3}
$$
先把 $A$ 表成 $2^l(2\rho)$，$\rho\in[1,2)$，再对 $\vartheta^l\omega$ 取那里的逼近即可。

给定 $g$，取 $z=g^{-1}0,\ r=(1-|z|)/8$，于是 $g(B_r(z))\subset B_{1/4}(0)$。确实
$$
 |g(w)|^2=\frac{|w-z|^2}{1-2w\cdot z+|w|^2|z|^2},
        \quad |w-z|\le r,\qquad
            1-|w||z|\ge 1-|z|.
$$
记 $J_{z,r}$ 为[仿射子球算子](../fixed/weight.md#任意子球及推进)。有
$$
      U_g J_{z,r}=2^{-D}V_g,\qquad \|V_g\|_{2\to2}\le1,\qquad
      U_g J_{z,r}v=c_g v,\qquad
      c_g=\left(\frac{r}{1-|z|^2}\right)^3\ge16^{-3}.               \tag{4}
$$
实际上把 $g(z+rw)$ 写为 $z'+r'g'(w)$，$g'$ 保球。按[子球的有限复合](../pairball/affine.md#平移的有限公式)，只须取 $V_g=J_{2z',2r'}U_{g'}$。这里 $2(|z'|+r')<1$，各项都是二阶收缩。末式用 $J_{z,r}v=r^3v_z$ 和[正底点的变换 (2)](../fixed/weight.md#积分与保测变换)。

由[完整热迹 (1)](../copy/purity.md#结论)，$2^{-D}$ 为 Hilbert–Schmidt 算子。取 $k(x)$ 为其二阶核第 $x$ 行的二阶范数，有
$$
                |2^{-D}f|\le k\|f\|_2,\qquad
                     \|k\|_2^2=\operatorname{Tr}4^{-D}.
$$
在 (3) 用 $A=ar$，由 (4) 得
$$
      \big(v-16^3 C'_m 2^{-mn} k\big)_+
                       \le c_g^{-1}|U_g J_{z,r} b|.
$$
与 $U_g\xi_a^\omega$ 配对，保正性和[子球的入口式 (5)](../fixed/power.md#移动正底态的球心)把右端积分上盖为
$$
            c_g^{-1}\int |b|J_{z,r}^*\xi_a^\omega\,dq
                         =c_g^{-1}\int |b|\xi_{ar}^\omega\,dq .
$$
将整段中 $n$ 改为 $n+n_m$ 吸收固定系数，得 (1)。这里只要求逐个参数作几乎处处的向量比较，最后的标量不等式才在参数上积分。

对混合后的 (1) 在 $k/v>2^{mn-1}$ 处用二阶，其余处用左端测试不小于 $v/2$，得
$$
          \mu(X/v>T)\le 4\,2^{-2mn}\|k\|_2^2+C_m' 2^{3n}/T .
$$
取 $2^n$ 与 $T^{1/(2m+3)}$ 同阶，再令 $m$ 足够大使 $2m/(2m+3)>p$，得 (2)。

## 真正不随尺度改变的一份角函数

取任一 $\vartheta$ 不变概率 $\pi$。若 $\pi(h^\omega\ne0)>0$，定义
$$
     h=\int d\pi(\omega)\int_1^2 L_{1/a}h^\omega\,
                                          \frac{da}{a\log 2},
          \qquad \xi=e^{-C}h.
$$
则 $h,\xi$ 均几乎处处有限且非零，有
$$
 \boxed{\begin{aligned}
          S_t h&=h,\qquad L_bh=h,\qquad U_y h=h,\\
          J_{z,r}^*\xi&=\xi,\qquad
              \int v\xi\,dq=+\infty .
 \end{aligned}}                                                     \tag{5}
$$
这里 $t,b>0$，$S_t=e^{-tH}$，$U_y$ 表水平平移，$|z|+r<1$。而一切 $U_g\xi$ 的概率混合满足 (1)–(2)。

由[驻定律上的矩](../fixed/station.md#驻定律上的矩)，$h^\omega\wedge Nv$ 逐向量可测。正酉运动在二阶强连续，故可先作该截断再非负换序，得到
$$
                 \xi=\int d\pi(\omega)\int_1^2 \xi_a^\omega
                                                   \frac{da}{a\log2}.
$$
由 (2) 可知 $\xi$ 有限。用 $w_n=(v-2^{-n}k)_+$，有
$\int h\,e^{-C}w_n\,dq<\infty$，且 $e^{-C}w_n\uparrow e^{-C}v=2^{-3}L_{1/2}v>0$，最后的等式见[正底热向量](../pairball/radial.md#只沿时间轴的有限变换)。故 $h$ 有限，也由这个严格正性知 $h\ne0$ 时 $\xi\ne0$。

各份原始函数有平移不变性和热调和性，任意伸缩后仍成立。因 $L_{1/2}h^\omega=h^{\vartheta\omega}$，先取 $\omega$ 平均所得关于 $\log a$ 的函数以 $\log2$ 为周期。再平均一周得 $L_b h=h$。于是 $J_{z,r}^*\xi=\xi$ 由[子球恒等式 (3)](../pairball/affine.md#平移的有限公式)直接给出。取 $z=0$，与 $v$ 配对，有
$\langle v,\xi\rangle=r^3\langle v,\xi\rangle$，只可能取正无穷。

同样，(1)–(2) 对全部 $U_g h$ 及其概率混合成立。确实 $C_\delta=e^{-\delta C}$ 满足 $C_\delta h=L_{1/\delta}\xi$，由 $C L_b=L_b b C$ 即得。任给 $N$，将 $C_\delta(h\wedge Nv)$ 乘 $U_g$ 后与 (1) 的测试配对，按正性由 $U_g L_{1/\delta}\xi$ 上盖。令 $\delta\downarrow0$，左槽在二阶强收敛，再令 $N\uparrow\infty$ 即得。

(5) 把驻定律中的正质量问题归约到满足精确伸缩不变的一份非负函数。这里的伸缩权为零。归一到有限正底矩所用的伸缩权三不能直接移来。还未证明满足 (1)、(5) 的非零函数不存在。
