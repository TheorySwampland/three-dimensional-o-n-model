# 单窗概率律按真实四阶亏损作一致展开

**研究推导，待复核。** 任意零场球面铁磁图或它们的局部极限态，单位自旋，$N\ge2$。取任意一枚非负实窗 $f$，使得 $X=\sqrt N\sum_i f_i s_i$ 的每个分量方差一。记
$$
     d=1-\mathbb E X_1^4/3,\qquad
     \nu_l=\mathcal L(X_1,\ldots,X_l),\qquad
           \gamma_l=\mathcal N(0,I_l).
$$
$\|\cdot\|_{\rm var}$ 为有号测度的变差范数，$\Delta$ 为普通欧氏 Laplace 算子。对 $N\ge l+13$，
$$
 \boxed{\qquad
          \left\|\nu_l-\gamma_l+\frac d8\Delta^2\gamma_l\right\|_{\rm var}
                           \le C_l d^{3/2}.
        \qquad}                                                     \tag{1}
$$
特别地 $l=1$ 时 $\Delta^2\gamma_1=H_4\gamma_1$。只要 $N\to\infty$，由 $d\le 2/(N+2)$，在任意相对速度的观察尺度上，单窗相对同方差高斯的总变差都有以 $d$ 为单位的一阶系数，余项相对为 $O_l(N^{-1/2})$。不必先识别 Gram 涨落或要求 $N d$ 有正下界。$d$ 的值本身在大尺度仍须另求，见[混合累积量](connected.md)。

以下也给出低分量数的界和任意固定阶的版本。不要求这枚窗支在立方体内。若给定固定数量的测试而各用不同的窗，(1) 没有直接给它们的联合展开。

## 高阶式

用[零点乘积 (2)](norm.md#用一个纯虚场控制长度下尾)中的 $\lambda_j$，记 $s_m=\sum_j\lambda_j^m$，故 $s_2=d$，$s_m\le d^{m/2}$ 于 $m\ge2$。对固定整数 $k\ge1$，写
$$
    P_k(t)=\left[\exp\left(-\sum_{m=2}^k\frac{s_m}{m} t^m\right)
                                     \right]_{\deg\le k}.
$$
则只要 $N\ge l+4k+5$，
$$
        \left\|\nu_l-P_k(-\Delta/2)\gamma_l\right\|_{\rm var}
                                     \le C_{l,k} d^{(k+1)/2}.        \tag{2}
$$
取 $k=2$ 就是 (1)。如果 $d=0$，整个向量的特征函数已经高斯。以下可设 $d$ 足够小，因为左边有只依赖 $l,k$ 的平凡界。

## 低频

用 $\widehat\mu(\xi)=\int e^{\mathrm i\xi\cdot x}\,d\mu(x)$。由旋转，令 $t=|\xi|^2/2$，有
$$
       \widehat\nu_l(\xi)=M(-t)
          =e^{-t}\exp\left(-\sum_{m\ge2}\frac{s_m}m t^m\right)
                              \qquad(\sqrt d\, t<1).
$$
这里一阶线性指数也已合入 $e^{-t}$。令 $S=c d^{-1/4}$，$c>0$ 充分小。在 $|\xi|\le 2S$ 上，对每个固定阶数 $j\ge0$，
$$
      |\nabla^j(\widehat\nu_l(\xi)-e^{-t}P_k(t))|
          \lesssim_{j,k,l} d^{(k+1)/2}
                                (1+|\xi|)^{2k+2+j}e^{-t}.           \tag{3}
$$
事实上将 $\xi$ 放到复多圆盘，中心在原实点，各半径 $c_l/(1+|\xi|)$，$t$ 以坐标平方和的一半延拓，改变有界。按 $z=\sqrt d\, t$ 把第二指数项视为单位圆盘内的解析函数，各对数系数绝对值至多 $1/m$。在 $|z|\le1/2$ 上展开余项至多为 $C_k |z|^{k+1}$。再用 Cauchy 即得 (3)。

取光滑实偶函数 $\chi$，在单位球等于一、二倍球外为零，记 $\widehat\psi_S(\xi)=\chi(\xi/S)$。由 (3) 与 Fourier 反演，
$$
         \|(\nu_l-P_k(-\Delta/2)\gamma_l)*\psi_S\|_{\rm var}
                                               \lesssim_{l,k} d^{(k+1)/2}.
                                                                    \tag{4}
$$
取比 $l$ 大的偶数阶作分部积分即可使逆变换可积。$\psi_S$ 是固定快降函数伸缩，积分一，各正阶矩为零，不要求非负。

## 小球与球面方向

写 $A=|X|/\sqrt N$，取均匀单位球面方向 $\omega$ 与 $A$ 独立，$X$ 可写成 $A\sqrt N\,\omega$。对任意固定 $h\le N$，有
$$
              \Pr(A\le r)\le C_h r^h,\qquad S^{-1}\le r\le1.         \tag{5}
$$
给定 $A\le r$，前 $h$ 分量的欧氏范数以至少一半的概率不超过 $\sqrt{2h}r$，只用方向的二次矩。取非负快降函数 $g$，在半径 $\sqrt{2h}$ 的球内至少为一，$\widehat g$ 支在单位球。例如取足够窄的非负对称频窗的逆变换再平方并乘常数。于是
$$
    \Pr(A\le r)\le2\mathbb E g((X_1,\ldots,X_h)/r)
        \lesssim_h r^h\int_{|\xi|\le1/r}
                                   |\widehat\nu_h(\xi)|\,d\xi
        \lesssim_h r^h .
$$
末步只用零点乘积给出的 $|\widehat\nu_h|\le e^{-|\xi|^2/2}$ 于低频。

写 $m=2k+2$。若 $N\ge l+2m+1$，则 $\sqrt N\,\omega$ 的前 $l$ 轴密度 $p_{N,l}$ 满足
$$
                 \|\nabla^m p_{N,l}\|_1\lesssim_{l,m}1.             \tag{6}
$$
密度是 $(1-|x|^2/N)_+^{(N-l-2)/2}$ 的归一化，指数大于 $m-1$，故弱导数只用球内公式。对大 $N$，归一化常数一致有界，导数逐项至多为 $C_{l,m}(1+|x|)^m e^{-|x|^2/4}$，因为每少一次方都带系数 $O(N)/N$。其余有限个 $N$ 用可积性即可。

## 撤去平滑

给定 $A=a>0$，伸缩以后的 (6) 右侧乘 $a^{-m}$。对密度作 $m-1$ 阶平移 Taylor，用 $\psi_S$ 的各阶矩，得到
$$
         \|\nu_l-\nu_l*\psi_S\|_{\rm var}
                   \lesssim_{l,m}\mathbb E\min(1,(SA)^{-m})
                   \lesssim_{l,m} S^{-m}.
$$
$A=0$ 时用常数一。末步在 (5) 取 $h=m+1$，分二进环带求和。对 $P_k(-\Delta/2)\gamma_l$ 的同一误差直接由可积导数给 $O_{l,k}(S^{-m})$。合并 (4) 即得 (2)。

## 较低维数

对一条实轴，所有 $N\ge2$ 都有
$$
 c d\ \le\ d_{\rm TV}(\nu_1,\gamma_1)
  \ \le\
    \begin{cases}
       C d^{1/8},&N=2,\\
       C d^{1/4},&N\ge3 .
    \end{cases}                                                       \tag{7}
$$
下界用 $t=1/2$，因 $\lambda_j\le1$，$\log M(-t)\le-t-dt^2/2$，用一次余弦测试即可。上界在 (3)–(4) 取 $k=1$。$N\ge4$ 时一阶可积导数有一致界，$N=3$ 为区间均匀密度，一阶导数为有限测度，故平移误差仍可按距离计。此时用 (5) 取 $h=2$ 即给 $S^{-1}$。$N=2$ 时方向密度在两端按距离负二分之一次幂发散，平移距离 $r$ 的一次范数误差至多 $C\sqrt r$，将两端长度 $2r$ 的部分单算、其余用一阶导数积分即可。以 (5) 的 $h=1$ 得 $O(S^{-1/2})$。这里 $d_{\rm TV}$ 用事件上确界。(1) 在较大 $N$ 已给出更精确的上界。
