# 时间矩形内的近接与平移

**研究推导，待复核。** 三维最近邻自由 XY、$\beta_\chi$。取[两桥近接](near.md)的独立普通桥 $A,B$、未归一乘积 $P$ 与盒窗 $f=\mathbf1_{Q_R}/(R^3\sqrt{a_R})$。假设 $Y_l=l^{o(1)}$。对两个闭整数时段 $I,J$ 记
$$
     S_{I,J}(v,h)=A_I\cap(B_J+v+Q_h),\qquad
               s_{I,J}(v)=|S_{I,J}(v,0)| .
$$
步列首末亦算一次到达，交点数按不同位置。$\operatorname{pack}_r(S)$ 为 $S$ 中能挑出的两两相距至少 $r$ 的点的最大数目，取最大范数。

## 任意时间矩形同时比较

存在固定 $0<\gamma<1$。给定 $\lambda,M,b>0$，有常数 $n$，使除去 $O(R^{-M})$ 的 $P$ 质量，
$$
 \boxed{\quad
    s_{I,J}(v)\le b\log R
       \quad\Longrightarrow\quad
   \operatorname{pack}_r S_{I,J}(v,\lfloor r^\gamma\rfloor)\le n .
         \quad}                                                       \tag{1}
$$
这里对所有时段 $I,J$、$v\in Q_R$、$R^\lambda\le r\le R^2$ 同时成立。没有要求 $I,J$ 是停时，也没有在各个矩形上重抽步列。

取 $T=\lceil R^{M+6}\rceil$。由[六面触及](image.md#不损失的方向)和 $G(x)\lesssim(1+|x|)^{-1}$，去掉任一路离开 $Q_{T/2}$ 的质量至多 $O(R^2/T)$。固定 $v,r$，将第二路平移 $v$。把两段各自外侧的尾在紧邻段的一条边处断开，再对各条尾求和。若某端已是原末端则不必断边。由[指定步列分解](../axis/pack.md#依次断开指定步列)先读两条保留部分，每个删边至多付常数，其方向只有六种。余图中每条尾对原外端求和至多为 $\|f\|_1\lesssim R^2$，未断的原端也用此界。这给出一个与 $I,J$ 无关的比较。对任意只读两张保留步列的非负量 $\Phi$，
$$
 \int \mathbf1_{\{A,B\subset Q_{T/2}\}}
     \sum_{I,J}\Phi(A_I,B_J+v)\,dP
    \ \lesssim\ R^8 T^{12}
             \int\Phi(\widetilde A,\widetilde B)\,dP_T .
$$
此处 $P_T$ 是整条独立桥在端窗 $f_T$ 下的乘积。每个保留末端改用 $f_T$ 至多付 $CT^3$，所有尾长及保留长度的求和正好计入各段的步列和。

在右侧取 $\Phi$ 为共同位置数至多 $b\log R$ 而 $Q_T$ 内的 $\lfloor r^\gamma\rfloor$ 近接至少能取出 $(2\ell+1)^2$ 个互离 $r$ 的点。所考察的只是两张访问集。由[给定支撑比较 (3)](multiplicity.md#对两个访问集直接比较)换成同图，付 $R^{Cb}$。令 $m=2\ell+1$，取[同图多近接 (1)](../axis/pack.md)的 $\alpha$ 及 $\gamma=\min(1,\alpha)/100$，该积分至多
$$
      C_m R^{Cb} r^{10m\gamma-\alpha\ell} Y_T Y_{4T}^{m-1}
       \le R^{Cb-\lambda\alpha\ell/2+o(1)} .
$$
先取 $\ell$ 足够大，外部多项式和 $O(R^5)$ 种 $v,r$ 的求和都能支付，得到 (1)。

特别，只要 $A_I,B_J$ 在某位移 $v$ 有超过 $n$ 个互离 $r$ 的交点，那么
$$
     \min_{|w-v|\le r^\gamma}
             s_{I,J}(w)>b\log R,\qquad |v|\le R/2,\quad r^\gamma\le R/2 .
                                                                    \tag{2}
$$
此处所有位移的结论使用同一个时间矩形，两条步列及 $I,J$ 全部可以在给定全路径后选定。
