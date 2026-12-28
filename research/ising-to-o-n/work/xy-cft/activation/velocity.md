# 在真实反例窗口同时压低磁步和完整速度

**研究推导，待复核。** 固定 $Q\in K$ 及[单矩判据](../sixshell/summation.md)的 $x_i,z_i,p_i,D_i,N,\rho,f$。取空间权四，$N<\rho\le N+1,\ \rho\ge2$。使用可以同时给[物理三次速度](../extended/stress.md)、[实际字母步](../extended/letter.md)及上述磁柱的同一份规则。令 $\ell=\log b$ 为一步的长度。速度包络 $a=H_\nu+\sigma$ 如[真实矩阵方程](../extended/matrix.md)，$\nu$ 可先取充分小，深度指数同时取能控制 $t^{\xi/2}$ 的小值。

## 先选反例列

若 W 失败，可选一列实际时刻 $i$，令 $d=D_i\to0,\ L=\log(\mathrm e/d)$，其中 $d>0$，满足
$$
 \begin{split}
       |f(x_i)|&=o(d^N),\qquad |x_i-z_i|=o(d),\\
       D_{i+j}+d_{\rho,4}(q_{i+j},p_i)&\le d^{1-o(1)},\\
       |u_{i+j}|+|f(x_{i+j})|&\le d^{N-o(1)},\qquad
                           u_l=x_{l+1}-x_l .
 \end{split}                                                       \tag{1}
$$
对每个固定 $C$ 在 $|j|\le C L$ 一致，磁律趋于 $Q$，各实际深度余量除以 $L$ 趋于无穷。第二行的首项用各处自己的参照，次项在整个窗口用同一份参照。这也给出[高度见证](height.md)所需的反例窗口，因为其中的矛盾只需 $|(q_i-p_i)\mathbf X|=o(d)$ 且 $D_i=d$。

回到[取峰的证明 (2)–(4)](../sixshell/summation.md#对同一份参照取折扣峰)，固定充分小 $\lambda>0$，对
$$
             A_l=\max\{D_l,|f(x_l)|^{1/N}\}
$$
用该处的邻域、初端、两向距离和折扣取峰。只看邻域缩至 $Q$、初端趋于无穷、两向距离除以 $\log(\mathrm e/A_l)$ 趋于无穷的起点。若在所有由此得到的峰 $i$ 均有 $|f(x_i)|\ge c A_i^N$，$c>0$，则所引证明从 (4) 起已经给 W。确实在峰的任一固定偏移处，所需的窗口上盖来自该文 (2) 和 $A_{i+j}\le e^{\lambda|j|}A_i$，其后的[实际磁步 (3)](../sixshell/divide.md#输入和结论)不使用任何稀有尾改进。故 W 失败时可取峰列使 $|f(x_i)|/A_i^N\to0$。这使 $d=D_i=A_i$，并由主化路长给 $|x_i-z_i|=o(d)$。

让 $\lambda=1/n$，$n$ 充分大，从各列选至 $|f(x_i)|/A_i^N\le1/n$、$L>n^2$、余量大于 $n L$ 且该范围磁律一致趋于 $Q$。$|j|\le C L$ 时 $A_{i+j}\le d e^{|j|/n}$，故 (1) 的第二行由同文 (2) 对 $O(L)$ 个相邻步求和即得。第三行也已给 $|f|$ 的界。在各 $i+j$ 以自己的 $p_{i+j}$ 作比较，稍大固定倍窗口内上盖仍为 $d^{1-o(1)}$。取 $\rho-\epsilon>N$，用实际磁步即得 $|u|$ 的界。$f\equiv0$ 时相同论证有效。
## 真实速度

任给 $\epsilon>0$，在 (1) 同一范围的实时间 $|s-t_i|\le C L$ 有
$$
         \boxed{\qquad
            H_\nu(s)+\sigma(s)\le C_\epsilon d^{\rho/2-\epsilon}.
         \qquad}                                                   \tag{2}
$$
允许 $\nu>0$ 在固定 $\epsilon$ 及作证明的有限表以后取小。此处所有全纯转移只用来检查原有的速度，主化阶数和正驻定参照不因这些检查而改变。

在每条三次正底轨道上取[正向坐标 (1)](forward.md#要取的坐标)，精度用 $\epsilon/2$。按[加入保正操作](../extended/chain.md)只扩充原先的表索引，固定柱与原速度 $v$ 不动。尤其[实际柱的一步冻结式 (1)](../extended/letter.md#冻结公式)仍读原先规则。先定该规则和相应的 $N,\rho$，再作上述有限次扩充。证明正向估计时用来控制高带的额外磁词只在物理极限使用。$t^{\xi/2}$ 窗口余量在选峰时可以按所需的更小深度指数取得。

令 $s$ 为 (1) 内的任意整数步时刻。若 (2) 失败，沿一列有 $w=a(s)\gg d^{\rho/2-\epsilon}$，$\sigma(s)=o(w)$。因 $N\ge\rho/2$，[磁实步 (2)](../extended/letter.md#冻结公式)和 (1) 给
$$
                   |P_{\rm m}v(s)|\le C|u_{i+j}|+o(w)=o(w).
$$
用到有限柱检测矩阵满秩，非磁块在基点为零。在无磁列时直接略去这一项。
因此在[完整三次矩阵 (1)](../extended/matrix.md#结论)中，沿子列可取
$$
       v(s)/w\longrightarrow v_*\in S_{\rm bot},\qquad
                                      |v_*|>0 .
$$
取 $\langle e_O,v_*\rangle\ne0$ 的一条轨道。对任意固定 $T>0$，矩阵趋零、$a$ 的固定倍局部上盖及 $v'=o(a)$ 给
$$
    \sup_{0\le h\le T}|v(s+h)/w-v_*|\to0,\qquad
                   \limsup\sup_{0\le h\le T} a(s+h)/w\le C_0 .
$$
后一常数可独立于固定 $T$，因为 $a\asymp|v|+\sigma$ 且固定 $T$ 时 $\sigma=o(w)$。由[正斜率](../extended/slope.md#结论)有
$$
       \frac{\mathfrak r_{+,O}(Z^0_{s+T})-\mathfrak r_{+,O}(Z^0_s)}{w}
                 \longrightarrow T c_{+,O}\langle e_O,v_*\rangle .
$$
而[实际坐标与全纯坐标的差](../extended/scalar.md#结论)只是 $O(a)$。两端的实际坐标均为 $O(d^{\rho/2-\epsilon/2})=o(w)$，故上式左端的模上极限至多 $2C C_0$，对每个固定 $T$ 同一。令 $T$ 足够大即矛盾。实时间与最近整数报告时刻只有有界距离，包络的对数 Lipschitz 界给其余的 (2)。

此结论把整条真实速度都压到近半阶。磁柱的 $d^{N-o(1)}$ 上盖没有自动传给物理速度，尤其不能由 (2) 推出 $d_{\rho,4}=o(d)$。
