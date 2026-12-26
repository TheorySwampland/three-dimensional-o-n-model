# 用重叠分块控制最近的李杨零点

**研究定理，推导待复核。** 取三维最近邻自由 XY，$0<b<\beta_\chi$，记全格零场点积二点为 $G_b$，$\chi=\sum G_b$，$m=m_{\rm ax}(b)>0$。令
$$
              \ell=\max(1,\lceil m^{-1}\rceil),
                   \qquad h_*=(\chi\ell^3)^{-1/2}.
$$
取任意有限自由子图，允许每条普通耦合 $0\le J_e\le b$。$X_i=\cos\theta_i$。则存在与 $b$、子图、表大小无关的 $c>0$，使任意复纵场表满足
$$
       \boxed{\qquad
         \max_i |h_i|<c h_*\quad\Longrightarrow\quad
                   \mathbb E_J\exp\left(\sum_i h_i X_i\right)\ne0.
          \qquad}                                                    \tag{1}
$$
这里所有场用同一实轴的自旋分量，系数可为复数，允许逐格变化及不同符号。紧支表的全格自由耗尽相同。无须柱曲率、临界非高斯性、热尺度或能量预测。没有对复温度作同样断言。

以下还给出对数系数界和[实磁压强的解析性](#实际正质量列)。所用的[远处实值比较加缩盘](../thermal/disk.md)在磁表上只需最初的体积半径界。能将半径提高到固定正数的关键是同向磁表的零点倒数偶次幂和具有同一个符号。

## 同向表上的幂和

先取非空有限点集 $A$，支在其中的实表 $0\le f_i\le1$，记
$$
       Z_A(z)=\mathbb E_J\exp\left(z h_*\sum_{i\in A} f_i X_i\right),
            \qquad P_A=\log Z_A .
$$
只从零起取对数。$A$ 缩小时仍用**原图**，只将其外的场置零。按[磁方向的李杨乘积](../../../ising-to-o-n/work/os/gaussian.md#leeyang-的单方向约束)，有 $\alpha_{A,j}>0$ 使
$$
 Z_A(z)=\prod_j(1+z^2\alpha_{A,j}^{-2}),\qquad
  p_k(A)=\sum_j\alpha_{A,j}^{-2k},\qquad
  s_A=\sup_j\alpha_{A,j}^{-2}.
$$
空乘积取一，相应上确界取零。$[z^{2k}]P_A=(-1)^{k-1}p_k(A)/k$，且
$$
       s_A^k\le p_k(A)\le s_A^{k-1}p_1(A),\qquad
               p_1(A)\le\frac{1}{4\ell^3}\sum_{i\in A}f_i^2.        \tag{2}
$$
末式用 $\mathbb E_J X_i X_j\le G_b(i-j)/2$ 和卷积的行和界。对 $k=1$ 取 $s_A^0=1$。用
$$
     n=1+\ell^{-1}\sum_{\lambda=1}^3
                        \big(\max_{i\in A}i_\lambda
                                    -\min_{i\in A}i_\lambda\big)
$$
记径，空集径为零。于是 $p_1(A)\le C n^3$。在 $|z|\le r_n=c_0 n^{-3/2}$，$c_0$ 充分小，所有子表都可用上面的级数，且 $|P|\le 2|z|^2p_1\le C$。这一初始圆盘的半径仍随体积缩小。

## 只在实场中比较远处

当 $n$ 大时，在最长方向上将包围盒取前、后各四分之三段，限制到 $A$ 得 $A_1,A_2$，二者覆盖 $A$，交为 $A_{12}$。有某个固定 $0<\rho<1$ 使两个子表径至多 $\rho n$，而两边独有的部分相隔至少 $c n\ell$。可用实坐标切分再取其中格点。设
$$
           D(z)=P_A(z)+P_{A_{12}}(z)-P_{A_1}(z)-P_{A_2}(z).
$$
实轴上用 $A_{12}$ 的同向场作公共背景，对两侧独有的场参数分别积分。由[纵向截断和横向响应](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，混合导数非负且只需零场单色核作上界。负实参数先整体反号。因此
$$
      0\le D(x)\le
          \frac{x^2 h_*^2}{2}
             \sum_{i\in A_1\setminus A_2,\,j\in A_2\setminus A_1}
                         f_i f_j G_b(i-j)
          \le C x^2 n^3 e^{-c n} \qquad(x\in\mathbb R).              \tag{3}
$$
最后用[整层正谱的尾](limit.md#同一格距和磁单位)，
$\sum_{|y|_\infty\ge t}G_b(y)\le C e^{-mt}\chi$，
并用 $m\ell\ge1$。中间带的场不必为零。这点使两张较短表的联合比较有指数小误差。

在 $|z|\le r_n$ 用初始界得 $|D|\le C$。上下半盘对 $\log|D|$ 作两常数估计，半径一半内对实直径的调和测度有固定正下界，故 $|D|\le C e^{-c'n}$。Cauchy 给出
$$
      |p_k(A)+p_k(A_{12})-p_k(A_1)-p_k(A_2)|
                    \le C k(C n^3)^k e^{-c'n}.                     \tag{4}
$$

## 从幂和到最近零点

取 $k=\lceil\log^3(2+n)\rceil$。对所有充分大 $n$，(4) 的右边至多一。因交集项非负，可以整项舍去。记 $S_A=\max(1,s_A)$，则
$$
       S_A^k\le C n^3 \max(S_{A_1},S_{A_2})^k,\qquad
       \log S_A\le\max_{i=1,2}\log S_{A_i}
                                 +C/\log^2(2+n).                    \tag{5}
$$
选取上式中较大的子表继续，直至 $n$ 低于上述固定门槛。每步径至少缩小一个固定比例，故从末端往回数，第 $j$ 步的对数径至少线性增长。所有加项之和一致有界。小径起步用 (2) 即可。至此得到 $s_A\le C$，常数不依赖表和原有限图。由 (2) 又有
$$
            p_k(A)\le C^{k-1}p_1(A)
                \le \frac{C^{k-1}}{4\ell^3}\sum_i f_i^2 .            \tag{6}
$$
本论证不会从有相消的复根幂和估计推出同样的最近根界。

## 任意复纵场

写 $\log\mathbb E_J\exp(h_*\sum_i g_i X_i)$ 在零处的 $2k$ 次齐次多项式为 $Q_{2k}(g)$，奇项为零。对 $\|g\|_\infty\le1$，把其实部及虚部各拆正负，得到不交符号的四份非负表 $f^{(1)},\ldots,f^{(4)}$，使
$$
            g=f^{(1)}-f^{(2)}+\mathrm i f^{(3)}-\mathrm i f^{(4)} .
$$
令 $q(z_1,\ldots,z_4)=Q_{2k}(\frac14\sum_a z_a f^{(a)})$。在 $[0,1]^4$ 上，(6) 给
$$
                    |q|\le C^k\ell^{-3}\sum_i |g_i|^2 .
$$
逐变量在 $0,1/(2k),\ldots,1$ 作 Lagrange 插值。对次数 $d=2k$ 的单变量多项式，在单位圆盘上插值基的绝对和至多
$$
       \sum_{j=0}^d 2^d\frac{d^d}{j!(d-j)!}
                                  \le (4e)^d .
$$
代入 $(1,-1,\mathrm i,-\mathrm i)$，利用齐次性取回 $4^{2k}$，仅改变固定底数。因此
$$
        |Q_{2k}(g)|\le C_1^k\ell^{-3}
                    \|g\|_\infty^{2k-2}\sum_i|g_i|^2 .              \tag{7}
$$
在足够小的固定复多盘上取和，所得解析函数的指数在原点邻域与配分函数相同，故在整个多盘相同，证明 (1)。在一半多盘内还得
$$
         \left|\log\mathbb E_J e^{\sum h_i X_i}\right|
                                    \le C\chi\sum_i |h_i|^2 .
$$
固定紧支表可令裸图至全格，因矩和配分收敛，(7) 一致可和。沿用同向表的 (6)，还可在 $\sum_i f_i^2$ 处保留实际磁方差，直接由 $p_1=h_*^2\mathbb E_J(\sum f_i X_i)^2/2$ 即得。

## 实际正质量列

现在取[实场压强](field.md)中的 $0<c_0\le Rm_{\rm ax}(b_R)\le C_0$，沿任一磁聚列，用该页 $\Psi_R(H)$ 的原格归一。因 $\chi\lesssim X_R,\ \ell\asymp R$，(1) 的盘包含 $|H|<c'$，常数不依赖格距。更确切地，该页[Stieltjes 表示 (9)–(10)](field.md#实压强与零点)中的正测度满足
$$
       \operatorname{supp}\lambda_R
          \subset [0,C\chi(b_R)/X_R],\qquad
       \operatorname{supp}\lambda\subset[0,C\nu(\mathbb R^3)] .       \tag{8}
$$
这是 (6) 的最近根界用在有限自由盒再送两次极限。故磁压强在实轴附近的同一条复带解析，$\Psi_R\to\Psi$ 在带内紧集上一致。事实上取 $c'$ 更小使 $1+sH^2$ 的实部在 $|\operatorname{Im}H|<c'$ 上至少为一半，再按 (10) 积分即可。所有零场导数由[根连通和 (7)](field.md#按直径控制各阶连通和)给出，它们现在在固定邻域按普通 Taylor 级数恢复压强，再沿实轴唯一延拓。

由 (8)，对固定 $H\ne0$ 还有定量比较
$$
     \frac{H^2}{6(1+C H^2\chi(b_R)/X_R)}
                 [-\Psi_R^{(4)}(0)]
          \ \le\ \Psi_R''(0)-\Psi_R'(H)/H
          \ \le\ \frac{H^2}6[-\Psi_R^{(4)}(0)] .                     \tag{9}
$$
将 $2\int sH^2/(1+sH^2)\,d\lambda_R(s)$ 与 $12\int s\,d\lambda_R(s)$ 比较即得。两个方向都定量，且允许 $\chi/X_R$ 趋于零。若另有[临界非高斯半径上的反向](field.md#临界非高斯半径上的反向)，$\liminf\chi/X_R>0$ 时 (9) 使最近根的阶也有反向约束。具体地，若在任意大的自由盒中统一提高 $c h_*$ 为 $A_R h_*$，$A_R\to\infty$，则 (8) 中上端随之除以 $A_R^2$，极限第四阶必为零，矛盾。这一反向仍依赖热磁信号。

[联合导数的 Gevrey 界](joint.md)在混合温度方向另有用途。单独沿磁场轴，(8) 比仅由其阶数推出的指数矩更强，且不需要任何临界预测。
