# 在分开外端的估计中只付当前区间的谱降幅

沿用[正交分开两对端点](wiretest.md)的三维最近邻零场铁磁 XY，自由态取 $\beta=\beta_\chi$，距离为最大范数。置
$$
 Y_R=\sum_{|x|\le R}K(x),\quad w_i=2^{3i}K(2^i e_1),\qquad
 S_i\asymp 2^{-2i}X_{2^i},\quad D_i=\log_2(S_0/S_i),
$$
其中 $S_i$ 固定为该文的非增轴谱。对所有整数 $N\ge 2$ 有
$$
 \boxed{\qquad
 1+D_N\ge c\left(\log_+\frac{N}{Y_{2^N}}\right)^2 .
 \qquad}                                                            \tag{1}
$$
这里 $\log_+ t=\max(0,\log t)$。更精确地，给定充分大的整数 $n$，令 $j=\lfloor n/40\rfloor$，
$$
 h=D_{n+1}-D_j,\qquad A_n=\sum_{i=j}^n w_i.
$$
有
$$
 \boxed{\qquad
 n\le C(1+D_{n+1})+C2^{C h}\left(A_n+2^{-c n}\right).
 \qquad}                                                            \tag{2}
$$
常数只依赖模型。特别地，若沿一列半径 $R\to\infty$ 有 $X_R\ge R^2/(\log R)^B$，其中 $B$ 固定，则同一列上
$$
 Y_R\ge c\log R\exp\left(-C_B\sqrt{\log\log R}\right).
$$
反过来，若沿一列 $Y_R\le (\log R)^{1-\epsilon}$，$\epsilon>0$ 固定，则同一列
$$
 X_R\le C R^2\exp\left(-c_\epsilon(\log\log R)^2\right).
$$
这两个推论都不假设其它半径上有幂律或一致倍增。

## 仅用区间内普通二点的比值

证明 (2)。若 $n\le C_0(1+D_{n+1})$ 则已得，以下取相反情形，$C_0$ 取充分大的模型常数。置
$$
 m=\lfloor n/4\rfloor,\quad s=\lfloor n/16\rfloor,\quad
 t=\lfloor s/2\rfloor,\quad L=2^m,\quad r=2^s,\quad S=S_j .
$$
使用[正交合并式 (2)](wiretest.md)，$a,a'=\pm re_2,\ b,b'=Le_1\pm re_3$，
$$
 k(L)\ge g(2r)^2G(a-b)^2
 \exp\left(-C\sum_x p_{ab}(x)p_{a'b'}(x)\right),\qquad
 p_{uv}(x)=\frac{\langle z_u z_v\bar z_x^2\rangle}{G(u-v)} .
$$
若 $w_m>1$，则 $\log w_m\le A_n$，若 $w_m\le1$ 则同样成立。由该文 (4)，$g(2r)\ge c2^{-C D_{n+1}}/r$，$G(a-b)\ge c2^{-C D_{n+1}}/L$。代入 $k(L)=2^{-3m}w_m$ 后
$$
 n\le C\left(1+D_{n+1}+A_n+\sum_x p_{ab}(x)p_{a'b'}(x)\right),       \tag{3}
$$
因为 $m-2s\ge n/8-1$。

估计右侧时改用相对尺度。在 $l\ge 2^j$ 有 $X_l\le C S l^2$，故 $g(l)\le C S/l$，由轴谱不增和位置比较即得。在 $2^j\le l\le8L$ 又有
$$
 g(l)\ge c 2^{-Ch} S/l.
$$
确实取 $v=\lceil C' 2^h l\rceil\le 2^n$，因 $h\le D_{n+1}< n/C_0$。由 $X_v\ge c S 2^{-h}v^2\ge 2X_l$ 取外壳。特别是 $G(a-b)\ge g(L+2r)\ge c2^{-Ch}S/L$。

## 两条开迹的区域求和

对 $(u,v)=(a,b)$ 或 $(a',b')$，置 $d(x)=\min(|x-u|,|x-v|)$，
$$
 I_i=\{x:2^i\le d(x)<2^{i+1}\},\quad B_i=64w_{i-2}.
$$
因 $t-2\ge j$，$\sum_{i=t}^n B_i\le64 A_n$。我们有
$$
 \sum_{d(x)\ge 2^t} p_{uv}(x)^2\le C2^{Ch}(A_n+2^{-n/2}).           \tag{4}
$$
具体对距 $x$ 均在 $[2^l,4\cdot2^l]$ 内的两端 $y,z$，$t\le l\le n$，由[径向反射界 (2)](radialcharge.md)
$$
 H_{yz}(x)=\langle z_y z_z\bar z_x^2\rangle
 \le CS2^{-5l/2}\sqrt{B_l}.
$$
当 $m\le i\le n$，$x\in I_i$，取 $l=i$，除以 $G(u-v)$，得 $p_{uv}(x)\le C2^{Ch}2^{-3i/2}\sqrt{B_i}$。超过 $2^n$ 后，另有 $p_{uv}(x)\le C2^{Ch}S L/d(x)^2$，用 $H_{uv}(x)\le G(u-x)G(v-x)$ 即可。平方求和时 $S\le S_0$，$L^22^{-n}\le 2^{-n/2}$。

当 $t\le i<m$，沿[背景三角链](weightaxis.md)从近端经 $x+2^l e_1$（$i\le l\le m-1$）接至远端。每步两距离都在上述某个 $[2^l,4\cdot 2^l]$ 中，每个 $l$ 至多用三次。实际所用两距离的最大值至多 $2L$，故一范数均至多 $6L$。每步对 $(H_{yz}(x)/(G(y-x)G(z-x)))^{1/2}$ 的贡献至多 $C2^{Ch} S^{-1/2} 2^{-l/4}B_l^{1/4}$。再乘 $(G(u-x)G(v-x)/G(u-v))^{1/2}\le C2^{Ch} S^{1/2}2^{-i/2}$，得到
$$
 \left(2^{3i/2}p_{uv}(x)\right)^{1/2}
 \le C2^{Ch}\sum_{l=i}^{m-1}2^{-(l-i)/4}B_l^{1/4}.                   \tag{5}
$$
取四次方，按 $|I_i|\le C2^{3i}$ 计点，几何核的 $\ell^4$ 卷积估计即得 (4)。

在距第一对的某个端头少于 $2^t$ 的区域，第二对的最小距离属于 $[r,3r]$，故由 (5)
$$
 p_{a'b'}(x)\le C 2^{Ch}2^{-3s/2}\sqrt{A_n}.
$$
第一对用 $p_{ab}(x)\le C2^{Ch} G(x-a)$ 或相应的 $b$ 端界，因另一端距 $x$ 至少 $L/2$。在此区域求和不超过 $C2^{Ch}X_{2^t}\le C2^{Ch}2^{2t}$。所以乘积总和至多
$$
 C 2^{Ch}2^{-s/2}\sqrt{A_n}\le C 2^{Ch}(A_n+2^{-s}).
$$
交换两对后同样成立，其余区域用 (4) 与 Cauchy–Schwarz。代回 (3) 即得 (2)。分母中的轴谱因子 $S$ 在 (5) 中完全消去，故指数代价只含 $h$。

## 累加互不相交的谱降幅

令 $Y=Y_{2^N}\ge1$。由 $K(x)\ge k(|x|_1)$ 在不交的一范数壳上求和，$A_n\le C Y$ 对 $n\le N$ 成立。只须处理 $N/Y$ 足够大且 $1+D_N\le(\log N)^2$ 的情形。取从 $\lfloor N/2\rfloor$ 开始逐次除以 $64$ 向下取整的整数 $n$，直到低于 $\sqrt{NY}$ 前为止。共有至少 $c\log(N/Y)$ 项，且各 $[\lfloor n/40\rfloor,n+1]$ 两两不交。当 $N$ 充分大时，$n\ge\sqrt N$ 使 (2) 的第一项至多 $n/2$。于是每项有
$$
 h\ge c\log(n/Y)-C\ge c'\log(N/Y).
$$
累加得到 (1)。对非二进半径，取 $N=\lfloor\log_2 R\rfloor$，用 $Y_R\ge Y_{2^N}$、$X_R\asymp X_{2^N}$ 即得开头两条推论。

这里先对固定点及尺度取有限自由盒热力学极限，再增大半径。临界性用于轴谱的存在与二点和比较，以及临界红外上界。式 (1) 允许 $Y_R$ 在 $\log R$ 量级，尚未得到所需的任意正增长指数。
