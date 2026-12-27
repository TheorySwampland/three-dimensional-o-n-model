# 三臂终点和时间的相对小集幂

**研究推导，待复核。** 用[归一三臂的分离占时](nativecell.md#结论)的三维最近邻零场球面、三四分量、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录、严格向外幂及有效图 $q$。沿用 $X_0,Y_0,x,y,f,\mathbb P_x,T_y^1,p_x,\beta_x,\mu$。两盒第一坐标间隙固定，$b_s/g_s$ 不要求正底。

## 结论

取 $\theta<(3-\rho)/3$，$\theta>0$。任给格点集 $A\subset sY_0$，写 $L(A)=m^{-1}\sum_{y\in A}T_y^1$，$m=s^3 b_s$。则
$$
 \boxed{\begin{gathered}
      \sup_{x\in sX_0}\|L(A)\|_{L^h(\mathbb P_x)}
                   \lesssim_{h,\theta}\mu(A)^\theta
                                  \qquad(1\le h<\infty),\\
      p_x(y)\lesssim\beta_x(y),\qquad
      \sup_{x\in sX_0}\int_{Y_0}
         \big[p_x(y)^a+\beta_x(y)^a\big]\,d\mu(y)
                     \lesssim_a1 \qquad(1\le a<3/\rho).
 \end{gathered}}                                                   \tag{1}
$$
$A$ 可以在给出图表和 $x$ 以后选择，尚未让它依赖实际三臂。由[混合价格 (3)](nativepair.md#在有效图上)，$a_x(f)/\gamma_x$ 作为 $y$ 的函数也有同一 $a$ 次积分界。这些都是实际磁投影的相对估计。

## 终点受时间控制

写 $X=z_x,\ Y=z_y$，不除以磁单位，$F=z_f$。在[带号表](nativecell.md#一个格胞内的单位)中用固定背景 $P=2X-2F$。在 $P$ 上再添一枚和两枚负 $Y$，正源取 $F+tX$。按[反号导数 (4)](../blocktilt/derivative.md#增加一枚负腿)，
$$
          2 C(P+X+F-2Y) C(P+F-Y)
              \ge C(P+2F-2Y) C(P+X-Y).                             \tag{2}
$$
相邻商的单调性在保留共同的平衡背景时同样成立，因背景只是分别对正负源作固定次数的微分。所有同点正负号在 (2) 保留。

由[分离角词](../frame/chamber.md#结论)和两个外窗的磁单位，
$$
        C(P+F-Y)\asymp b_s\sqrt{g_s},\qquad
        C(P+2F-2Y)\asymp b_s^2 .
$$
第二式下界可在参考配对中让 $X,Y$ 两次互接，其余窗彼此相接。另一方面
$$
     C(P+X-Y)=6\sqrt{g_s}\,A_{3,x}(f) p_x(y),\qquad
     C(P+X+F-2Y)\lesssim b_s A_{3,x}(f)\beta_x(y),
$$
末项正是[三臂一访和混合价格 (2)–(3)](nativepair.md#两根极点间的比较)的合用。故得 $p_x(y)\lesssim\beta_x(y)$。

## 每条树边只付实际用到的次数

沿用[转移第三根 (6)–(8)](nativecell.md#把第三根移到辅助表)，$k$ 为大奇数，$r$ 为子胞边长。对该页 (6) 右边两种输出，原点 $x$ 单独成组，$k$ 枚内标记各度数至多二。指定配对在这 $k$ 枚标记上的内部边数至多 $k$，每根边保留重数。可将 (7) 中的树因子改成
$$
     \sum_{\mathcal T}\ \sum_{\substack{n_e=0,1,2\\
                                     \sum_e n_e\le k}}
                                  \prod_{e=ij\in\mathcal T}D_{ij}^{n_e}.
                                                                    \tag{3}
$$

确实，[指定边计价 (1)](../rise/inner.md#有限图计价)给一条 $ij$ 内边的费用是最大生成树的 $i,j$ 路径上最小的 $D$，所以可任选这一路径的一条树边计费。每条树边给两个可用名额，同时选择不同名额满足 Hall 条件。对任一子批内部边，把它们的树路径合并成森林。每个非空分支若有 $n$ 个顶点，则路径落在其中的内部边总数至多 $n$，因为各标记的度数至多二；而 $n\le2(n-1)$。故沿涉及分支求和即可。一旦取了 (3) 中全部树和指数之和，实际最大生成树的选择可随位置变化。

在胞 $E$ 内只在 $A$ 上取标记。令 $\epsilon=\mu(A)$。取 $\beta_x$、$p_x$ 所在位置或任一预定位置为根，去掉叶子时用 (7) 的二次行界及 Hölder，
$$
       \frac1{r^3}\sum_{y_j\in E\cap A}^{*}D_{ij}^{n_{ij}}
           \lesssim (s/r)^{2\eta}
                   \min\{1,\epsilon(s/r)^3\}^{1-n_{ij}/2}.
$$
零指数直接读体积。严格间距的其它限制可在每步放开。于是所有非根位置合计至少留下 $k/2-1$ 次体积分数。所有子胞根的总和仍由该页的 $1+U$ 支付，现由[全盒时间矩 (1)](nativecell.md#结论)给 $U\lesssim1$。

因此[同一分格递推](nativecell.md#只固定一枚标记的分格自洽)的第 $r$ 档分离项至多为
$$
 C_{k,J,\eta}(r/s)^{k(3-\rho-3\eta)-12}
                       \min\{1,\epsilon(s/r)^3\}^{k/2-1}.
$$
先取 $\eta$ 足够小，再取 $k\ge h$ 足够大，使 $k\theta<k/2-1$ 且 $\xi=k(3-\rho-3\eta-3\theta)-12>0$。上界至多 $C_{k,J,\eta}\epsilon^{k\theta}(r/s)^\xi$。集中项的递推系数 $C_k$ 与细分比 $J$ 无关，选 $J$ 使 $C_k<J^\xi$。底档上界 $C_{k,J}s^3/m^k$ 在 $\epsilon\ge s^{-3}$ 时可用同一上界，$\epsilon=0$ 时原命题平凡。这证明 (1) 第一行。

特别 $\int_A\beta_x\,d\mu\lesssim\mu(A)^\theta$。用 $A=\{\beta_x>t\}$ 给出尾率 $O(t^{-1/(1-\theta)})$，让 $\theta$ 充分接近 $(3-\rho)/3$ 得第二行。
