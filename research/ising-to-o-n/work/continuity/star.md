# 消去一个点后的高温界

取有限无自环图，单位球面自旋，整数 $N\ge2$，零场，边耦合 $J_e\ge0$，平行边先相加。写 $g_{ij}=\langle s_i\cdot s_j\rangle$。令
$$
 F_N(t)=\sum_{k\ge0}\frac{(t/2)^k}{k!\prod_{a=0}^{k-1}(N+2a)},\qquad
 c_N(t)=\frac{2F_N'(t)}{F_N(t)},\qquad t_i=\sum_u J_{iu}^2 .
$$
则
$$
 0\le g_{ij}\le\mathbf1_{\{i=j\}}+c_N(t_i)\sum_u J_{iu}g_{uj}.
 \tag{1}
$$
只用 $c_N(0)=1/N$ 代替 $c_N(t_i)$ 也成立，有任一正邻边时 $c_N(t_i)<1/N$。

对 $i\ne j$，先把 $i$ 积掉。写 $H=\sum_u J_{iu}s_u$，$\mathbb E_-$ 是删去 $i$ 的 Gibbs 期望。由单点球矩
$$
 g_{ij}=\frac{\mathbb E_-[(H\cdot s_j)2F_N'(|H|^2)]}{\mathbb E_- F_N(|H|^2)},
 \qquad
 \sum_u J_{iu}g_{uj}
 =\frac{\mathbb E_-[(H\cdot s_j)F_N(|H|^2)]}{\mathbb E_- F_N(|H|^2)}.
$$
若只求 $1/N$，两式分子按 $|H|^2$ 展开，对应系数比是 $1/(N+2k)$。权重非负，因为余图边指数和所有点积都可展开为非负系数的坐标单项式，而球矩非负。绝对收敛由有限图和指数级数直接给出。相同论证给 $g_{ij}\ge0$，$i=j$ 时用 $g_{ii}=1$ 即可。

为得 (1)，改按 $|H|^2-t_i=2\sum_{u<v} J_{iu}J_{iv}s_u\cdot s_v$ 展开，权重仍非负。系数比是 $2F_N^{(k+1)}(t_i)/F_N^{(k)}(t_i)$。令 $A$ 的概率质量正比于 $F_N$ 在 $t_i$ 的各项，对 $t_i>0$ 则 $c_N(t_i)=2\mathbb E A/t_i$。令
$$
 w_k(a)=\prod_{b=0}^{k-1}(N+2a+2b)^{-1}.
$$
由级数 $2^k F_N^{(k)}(t_i)=F_N(t_i)\mathbb E w_k(A)$ 可知上述系数比是 $2\mathbb E[A w_k(A)]/(t_i\mathbb E w_k(A))$。递减权与 $A$ 的协方差非正，故得 (1)。又 $c_N(t_i)=\mathbb E (N+2A)^{-1}<1/N$。

三维偶周期边长至少四，常数耦合 $\beta$ 时，若 $6\beta c_N(6\beta^2)<1$，则逐行求和给
$$
 \sup_L\chi_L(\beta)\le[1-6\beta c_N(6\beta^2)]^{-1}.
$$
还可显式给出
$$
 \boxed{\displaystyle \beta_*>\frac{N}{6-N/(N+2)}>\frac N6.} \tag{2}
$$
事实上当 $t>0$ 时，将 $N$ 换成 $N+2$ 相当于按 $w_1(A)$ 倾斜上述 $A$ 律。又 $(N+2)/(N+2+2a)\ge N/(N+2a)$，对 $a>0$ 严格，故 $(N+2)c_{N+2}(t)>Nc_N(t)$。系数比较给 $F_N=F_{N+2}+t F_{N+4}/(N(N+2))$ 及 $2F_N'=F_{N+2}/N$。于是
$$
 1=Nc_N+t c_N c_{N+2}>Nc_N+t\frac{N}{N+2}c_N^2 .
$$
令 $t=6\beta^2$。若 $6\beta c_N(t)\ge1$，则 $1>N/(6\beta)+N/(6(N+2))$。这在 (2) 所给的分界及其左侧不可能。由连续性，严格收缩延伸至分界右侧的一个邻域。按[周期端点](endpoint.md)的定义即得 (2)，不使用磁化率随温度的单调性。
