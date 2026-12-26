# 两次改变动量尺度消去单点高斯场的混合交换子自由度

**研究推导，待复核。** 取[两侧创建算子](../modular/quantumline.md)、[窄波包读数](beam.md)及[光面标架的 Lorentz 极限](frame.md)。用 $\mathcal K=\Pi\mathcal H$ 作标签空间，$p=P_v$，$\mathcal M=M(W)$，$W=\{u>0,v<0\}$。则混合交换子在整个磁空间成立
$$
 \boxed{\quad
       C(h,k)=\langle h,k\rangle\,1
                         \qquad(h,k\in\mathcal K).
       \quad}                                                       \tag{1}
$$
特别在 $\mathcal H_{\rm fin}=\bigcup_{E<\infty}\mathbf1_{[0,E]}(p)\mathcal H$ 上，每个 $p$ 正紧频段的标签都给
$$
               a_L(h)=a_R(h),\qquad a_L^*(h)=a_R^*(h).
$$
未假定零半径部分在正质量上消失，也未假定标度或共形协变。

## 固定的一对算子

在反楔与正楔取局部有界算子 $A'\in\mathcal M', A\in\mathcal M$，各自用单位元附近光滑紧支的 Poincaré 群卷积平滑，支撑仍在各自楔内的小双锥。因此群作用按算子范数连续，真空向量在 $\operatorname{Dom}p$ 内。在任一固定小双锥中这类真空向量的线性包稠密，由更小双锥的循环性和近似单位即可。记 $B=A'^*A$。

由[混合交换子 (7)](../modular/quantumline.md#混合交换子)的 $(p,Y)$ 对角性和范数界，存在本质有界的算子函数 $T(p,y)$，值在重数空间 $\mathcal V$ 上，使
$$
      \langle A'\Omega,C(h,k)A\Omega\rangle
             =\int\langle h(p,y),T(p,y)k(p,y)\rangle\,\frac{dp}p\,dy.
                                                                    \tag{2}
$$
事实上有界形式由一个与全部乘法投影交换的有界算子给出。用 $\mathcal V$ 的可数正交基逐矩阵元读标量乘子，几乎处处的算子范数上界由有限有理线性组合与局部测试取得。允许 $\mathcal V$ 为零，此时 (1) 已成立。

令 $D_n$ 为[缩放 (3)](beam.md#两种横向缩放)。下文先取 $\rho_n=1$。对几乎每个 $y_0$，同时对任意 $h,k\in\mathcal K$ 有
$$
 \lim_{n\to\infty}\langle D_n h, B D_n k\rangle
       =\int\langle h(r,z), T(r,y_0) k(r,z)\rangle\,\frac{dr}r\,dz .
                                                                    \tag{3}
$$
由[读数 (4)](beam.md#读出混合项)，只需对 (2) 代入缩放，得到 $T(r,y_0+z/n)$。对 $r$ 正紧区间的阶梯函数及 $z$ 紧支阶梯函数乘固定基向量，按 $y$ 的 Lebesgue 微分定理即得。取可数稠密表及共同范数上界，得到上述断言。

## 小旋转消去频率

固定任意 $b\ne0$，对 [Lorentz 极限 (1)](frame.md#动量变换)的第一行取中心 $y_0$，所得酉记为 $V_n$。由于 $V_n$ 对应的群元趋于单位元，
$$
                         \|V_n^* B V_n-B\|\to0 .
$$
又 $V_n D_n h-D_n L_G h\to0$，其中 $G$ 第一行为 $(1,b)$、第二行为 $(0,1)$。故 (3) 右侧在两槽同时施 $L_G$ 时不变。以 $w$ 表 $z$ 的 Fourier 对偶变量，乘子 $T(r,y_0)$ 不作用于 $w$。变换 $L_G$ 在无质量壳上将 $(r,w)$ 送到
$$
            r'=\frac{(r+bw/2)^2}{r},\qquad
            w'=w+bw^2/(2r).
$$
由于它在重数空间为恒等，得到
$$
                      T(r,y_0)=T(r',y_0)
                    \quad\text{对几乎所有 }(r,w).
$$
固定几乎每个 $r$ 后，右侧的 $r'$ 随 $w$ 在每支上扫过整个正半轴，除去一点后导数不为零。因此存在本质有界 $T_0(y)$ 使
$$
                      T(r,y)=T_0(y)\quad\text{几乎处处}.            \tag{4}
$$
可按 $r\in[1,2]$ 取平均来选可测版本。

## 固定旋转使两边落在同一楔

现在换成 $\rho_n=n$。仍由[窄波包读数 (4)](beam.md#读出混合项)和 (2)，在新的缩放中出现的是 $T(nr,y_0+z/n)$。由本页 (4)，(3) 继续成立，只须将其右侧换为
$$
                 \int\langle h(r,z),T_0(y_0)k(r,z)\rangle
                                      \,\frac{dr}r\,dz .             \tag{5}
$$
这里的 $n$ 是整数，可同时忽略所有伸缩后的零测例外。

任意固定 $R>0$。一开始选择 $A',A$ 所在的两颗小双锥时，分别取在反楔与正楔内，且都要求 $y>R+|t|+1$。这两处仍有非空开集。取 $y_0\in[-R,R]$ 为 (5) 成立的点。绕 $(t,x_1,y)=(0,0,y_0)$ 做一次空间直角旋转，把 $y-y_0$ 送成 $x_1$，对应酉记为 $V$。于是
$$
                         V B V^*\in\mathcal M .
$$
因为旋转后的两颗双锥都满足 $x_1>|t|$。此时使用 [Lorentz 极限 (1)](frame.md#动量变换)第二行。以 $L$ 表相应的无质量壳酉，$V D_n h-D_n L h\to0$，因此
$$
 \begin{aligned}
  \lim_n\langle D_n h,B D_n k\rangle
      &=\lim_n\langle D_n L h,(V B V^*) D_n L k\rangle\\
      &=\langle h,k\rangle\,\omega(B).
 \end{aligned}
$$
第二行只用[单侧读数](beam.md#读出混合项)，因为 $V B V^*\Omega\in\operatorname{Dom}p$，且真空不变。对单侧读数用不着再作 Lebesgue 点选择。比较 (5)，得到对这对算子有
$$
                T_0(y)=\omega(B)1_{\mathcal V}
                          \qquad\text{在 }[-R,R]\text{ 几乎处处}.
$$

## 回到整空间

因此对所有横向支在 $[-R,R]$ 的 $h,k$，有
$$
   \langle A'\Omega,C(h,k) A\Omega\rangle
     =\langle h,k\rangle\langle A'\Omega,A\Omega\rangle.
$$
两颗小双锥里各自制备的向量稠密，$C(h,k)$ 有界，便得算子等式。令 $R\to\infty$，由对标签的范数连续性得 (1)。

最后固定标签 $h$ 的频带为 $[\delta,D]$，$\delta>0$。在共同不变域 $\mathcal H_{\rm fin}$ 上记 $d=a_L(h)-a_R(h)$。由 (1) 及[同侧正则交换关系](../modular/quantumline.md#两边的族)，有 $[d,d^*]=0$，所以 $\|d\xi\|=\|d^*\xi\|$。在 $p<\delta$ 上 $d$ 为零，故 $d^*$ 也为零。若 $d^*$ 已在 $p<j\delta$ 上为零，则 $p<(j+1)\delta$ 上的 $d$ 由转移界及伴随关系仍为零。归纳即得宣称的两式。
