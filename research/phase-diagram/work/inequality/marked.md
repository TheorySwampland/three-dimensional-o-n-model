# 标记端点角核的插值正性

研究推导，待复核。沿用[普通角核的乘法与卷积](jack.md)及[二行格点](grid.md)。$A=x-y,S=x+y,T=1+xy$，$F_{a,b}=S^a Z_b$，$\mathcal C$ 是这些核的非负锥。这里给出比有序球谐次数更强的一种传递。对 $N\ge3$ 有
$$
      \boxed{\quad (A\mathcal C)*\mathcal C\subseteq A\mathcal C .\quad} \tag{1}
$$
普通核的相乘封闭也立即给出 $(A\mathcal C)\mathcal C\subseteq A\mathcal C$。因此若单标记网络的所有串联及并联旁支都由串并联生成，最后的两点核为 $A H(S,T)$，$H\in\mathcal C$。这时若总度数使 $H$ 关于 $S$ 为偶，则 $H$ 在整个物理区非负。若为奇，则 $H$ 在 $S\ge0$ 上非负，在 $S\le0$ 上非正。确实 $T\ge|S|$ 时 $Z_b\ge0$。这保留了给定两组端点夹角后的符号信息。允许任意图作串联旁支时，[反对称球谐展开](weyl.md#有序的次数)仍然可用，但 (1) 只在旁支属于 $\mathcal C$ 时适用。

## 反对称的读数

写 $\mathcal L_\pm=\mathcal L_x\pm\mathcal L_y$ 为两份角 Laplace 算子的和及差，$\lambda_i=i(i+2\gamma)$，$\gamma=(N-2)/2$。则
$$
  -\mathcal L_- F_{a,b}=a(a+2b+2\gamma) A F_{a-1,b}.                 \tag{2}
$$
确实 $\mathcal L_- Z_b=0$，由三向量表示把两份分别作用于旋转平均前的 $(1+u\cdot v)^b$ 即见。另有 $\Gamma_-(S,S)=-AS$，$\Gamma_-(S,T)=-AT$，故 $\Gamma_-(S,Z_b)=-b A Z_b$。由乘积法则得 (2)。

记 $m\ge1$，考察 $i>j$ 且 $i+j\le m$，$i+j\equiv m\bmod2$。由 (2)，对 $a=m-2r$，$0\le d\le r$ 且 $a\ge1$，有
$$
 \frac{\widehat{A F_{a-1,r-d}}(i,j)}
            {\widehat{A S^{m-1}}(i,j)}
    = \frac{m(m+2\gamma)}{a(a+2r-2d+2\gamma)}
                       \frac{\widehat{F_{a,r-d}}(i,j)}{W_m(i,j)}.    \tag{3}
$$
分母中的反对称读数为 $(\lambda_i-\lambda_j) W_m/[m(m+2\gamma)]>0$。现在普通格点 $u=(m-i+j)/2,v=(m-i-j)/2$ 中，严格次序 $i>j$ 只去掉了 $m$ 偶时的末一行。由[格点上的乘子](jack.md#格点上的乘子)，(3) 右端是 $P_{r,d}$ 的正常数倍。去掉的行所对应的多项式在剩余格点上恒零，见[格点平移](grid.md#格点平移)。所以同一乘法锥限制到 $i>j$，仍由 (3) 的左端读数生成。

固定总次数上界 $m$，将普通、标记两项分别除以 $W_m,\widehat{A S^{m-1}}$，可用格点锥的乘法处理。和[普通卷积](jack.md#由乘子回到卷积)一样，还需在格点锥中补回 $W_m$，它由 $S^m*S^m$ 的普通核正性给出。读数相乘后回去便得 (1)。不同奇偶时卷积为零，同奇偶时取两项总次数的最大值作 $m$ 即可。
