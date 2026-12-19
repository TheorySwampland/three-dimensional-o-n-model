# 用零场周期态检验有序区与纵向振幅

三维最近邻单位球面模型，固定 $2\le N<\infty$。记零场偶周期立方体边长 $n$ 的律为 $\pi_{\beta,n}$，其无限体积极限为 $\pi_\beta$。以下把[磁化长度定理](sphere.md)与[遍历态的红外极限](ergodic.md)之后的两个缺口，写成同一个内部不变读数的一阶和二阶条件。全程无需在有限图上选方向或加外场。

取非负光滑紧支撑 $f$，$\int f=1$，对充分大的实数 $R$ 置
$$
 w_R(x)=\frac{f(x/R)}{\sum_z f(z/R)},\qquad
 M_R=\sum_x w_R(x)s_x,\qquad B_R=|M_R|^2,
 \qquad I_f=\iint\frac{f(u)f(v)}{4\pi |u-v|}\,du\,dv>0 .
$$
记 $b_R(\beta)=\pi_\beta(B_R)$。写 $m=m_*(\beta)$。在任何紧区间 $K\subset(0,\infty)$ 上有
$$
 0\le b_R(\beta)-m^2\le C_{K,N,f}/R,\qquad
 \operatorname{Var}_{\pi_\beta} B_R\le C_{K,N,f}(m^2/R+R^{-2}).           \tag{1}
$$
若固定 $\beta$ 且 $m>0$，以 $a_T,a_L$ 表示相应有序平移遍历态的横向、纵向自由场系数。则
$$
\begin{aligned}
 \lim_{R\to\infty}R(b_R(\beta)-m^2)
   &= I_f[(N-1)a_T+a_L],\\
 \lim_{R\to\infty}R\operatorname{Var}_{\pi_\beta}B_R
   &=4m^2 I_f a_L .                                                     \tag{2}
\end{aligned}
$$
特别地，只须证明对每个有序 $\beta$，一只固定正窗的
$\liminf_{R\to\infty}\lim_{n\to\infty}R\operatorname{Var}_{\pi_{\beta,n}}B_R=0$。
此时全部向量测试、全部正实尺度的纵向消失都随之成立。还可以只对两只支撑分离的正窗检验相应的协方差，(2) 第二式右边改用交叉牛顿积分，仍严格正乘 $a_L$。

证明时先取磁化为 $me$ 的一个平移遍历分量。$B_R$ 在每个分量下有相同分布，因为各分量只差整体旋转。写 $V_R=M_R-me$，则
$$
                  B_R=m^2+2m e\cdot V_R+|V_R|^2 .
$$
由[格点高斯支配 (2)](ergodic.md#一任何平移不变态的高斯支配)，每分量的次高斯参数平方为 $O_K(R^{-1})$，只须将三维格点格林核与两份权相乘求和。因此 $\mathbb E|V_R|^4=O_{K,N,f}(R^{-2})$，得 (1)。由 Riemann 和，$\sqrt R\,V_R$ 与该分量中心化场在 $f$ 上的 $R^{-5/2}$ 读数只差趋一的确定因子。由全部二阶矩收敛得 (2)，其中二次余项在乘 $\sqrt R$ 后均方趋零。两窗联合证明相同。

## 若有重入

若存在 $\beta_{\rm ord}<b$ 而 $m_*(b)=0$，必有 $0<a<b$ 且 $m_*(a)>0$。任取这样的 $a,b$。记 $C_{xy}=s_x\cdot s_y$，$C_d$ 为邻边读数。取两支撑分离的非负归一窗 $f,g$，分别给权 $w_R^f,w_R^g$。对所有充分大的 $R$，再对所有充分大的偶数 $n\ge n_0(R)$，必有
$$
 \int_a^b\sum_{x,y} w_R^f(x)w_R^g(y)
       \sum_{d\ {\rm 周期边}}
       \operatorname{Cov}_{\pi_{\beta,n}}(C_{xy},C_d)\,d\beta
       \le-\tfrac12 m_*(a)^2 .                                         \tag{3}
$$
确实固定 $R,n$ 时左边是 $\mathbb E(M_R^f\cdot M_R^g)$ 从 $a$ 到 $b$ 的增量，有限配分可求导。在两个固定温度先送 $n$ 到无穷，增量由 (1) 的两窗版本等于 $-m_*(a)^2+O_{a,b}(R^{-1})$。不必在无限图交换微分和极限。

这里保留了离 $x$ 或 $y$ 至多固定 $k$ 步的所有 $d$。远端与近端自旋虽在遍历分量中混合，三点式中的近端与邻边仍可能相关，不能直接断言该局部贡献消失。原式 (3) 只要求在齐次周期原图把一条宏观长测试键与所有近邻边的协方差相加。不需逐键符号或非齐次图上的单调性。若能排除此固定区间的负增量，则排除重入。对一般分量数，(2) 的零方差条件和 (3) 的排除仍未证明。
