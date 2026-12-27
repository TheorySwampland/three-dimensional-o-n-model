# 在真面加纵磁腿后保留二荷预测的矩

**研究推导，待复核。** 沿用[两个微观翻转](flip.md#记号及结论)的三维最近邻零场单位球面、固定有限 $N\ge3$、偶周期磁化率端点的原温度周期选态、W 及 $3/2<\rho<2$ 宽二荷纪录的共同分离子列。和该处一样，先送柱宽，再送格距。本页用真实零层加场，同时取奇偶部分。可保留单枚磁腿，亦可加任意固定剂量的实场。

## 结论

记 $a=[1]$，$X$ 为纵轴，横轴用 $Y_j$。对固定严格正侧点 $x$ 及任意横向单位向量 $j$ 用
$$
     q(x,j)=\frac2\alpha\nu D_{ej}(x)+(\nu Y_j(x))^2,\qquad
     D_{ej}(x)=((s^e(x))^2-(s^j(x))^2)/b_R .
$$
$\nu=[\,\cdot\,]/a$ 在偶指标上使用。给定有限组零层非负光滑紧支窗 $f_i$，亦可用固定方片，$X_i=X(f_i)$ 以 $R^{-2}$ 面元读。$L_i$ 表示在 Walsh 坐标中的乘 $X_i$，各自是非负矩阵且两两交换。令
$$
           F(\xi)=p(\xi)\exp\Big(\sum_i t_i\xi_i\Big),
$$
$p$ 为非零非负系数多项式，$t_i\ge0$，每一枚窗都非零。写
$$
   P=F(L)a,\qquad d\eta_F=P^2\,d\lambda/\|P\|_2^2,\qquad
   q_F(x,j)=F(L)(a q(x,j))/P\quad(P>0).
$$
输出可只在一个奇偶部分，如单枚磁腿给奇部。若两部分皆有则合并归一。

以下 $\mathbb E_F^{\rm G}$ 表示一份中心高斯在 $F(\xi)^2$ 换权并归一下的期望。其协方差在换权前为
$$
      \mathbb E \xi_i\xi_l=G(f_i,f_l),\qquad
      \mathbb E Z_x\xi_i=G(x,f_i),\qquad
      \mathbb E Z_x Z_y=G(x-\vartheta y).
$$
对任何固定有限表，$q_F$ 在 $\eta_F$ 下有全部固定阶矩界，负部在全部这些范数趋零。对横轴同时取限时它仍给出正半定矩阵，且
$$
 \boxed{\begin{aligned}
      \lim_R\mathbb E_{\eta_F} q_F(x,j)
                &=\mathbb E_F^{\rm G} Z_x^2 ,\\
      \lim_R\mathbb E_{\eta_F} q_F(x,j) q_F(y,l)
                &=\mathbb E_F^{\rm G} Z_x^2 Z_y^2
                  +\frac{1+(j\cdot l)^2}{\alpha^2}k(x-\vartheta y),
                      \qquad k=K-2\alpha^2G^2 .
 \end{aligned}}                                                     \tag{1}
$$
允许 $y=x$。给定窗时，高矩常数可以依赖次数及场强。纵轴不再关于输入与输出对称，下文另有输入侧的一项非负误差。

## 保留反射内积

对固定横向值，$F(L)$ 是对称非负矩阵。取记录 $S$ 为输入、$T$ 为输出，同一横向值上用联合密度
$$
            a_S F(L)_{ST}P_T/\|P\|_2^2 .
$$
相对于横向先验乘两个指标的计数。于是 $q_F$ 是真实条件均值，输入边缘为
$$
            d\zeta_F=a\, F(L)^2 a\,d\lambda/\|P\|_2^2 .
$$
对任何输入 $b$ 有
$$
 \left\|\frac{F(L)(ab)}P\right\|_{L^p(\eta_F)}
   \le\|b\|_{L^p(\zeta_F)}
   \le\left(\frac{\|F(L)^2a\|_2}{\|P\|_2^2}\right)^{1/p}
                              \|b\|_{L^{2p}(a^2d\lambda)}
                   \qquad(p\ge1).
                                                                    \tag{2}
$$
末项系数括号趋于 $\sqrt{\mathbb E F(\xi)^4}/\mathbb E F(\xi)^2$，由[面内磁矩](../fock/odd.md#面窗极限)及实磁次高斯界可知。故[留轴预测](../blocktilt/reservoir.md#结论)给所称高矩和正半定性。特别单一归一窗的单枚磁腿时括号趋于 $\sqrt3$，与窗形无关。

对 $b,c$ 为各份 $q$ 或常数一，两份输出的内积是
$$
      \frac{\langle F(L)(ab), F(L)(ac)\rangle}{\|P\|_2^2}.           \tag{3}
$$
若 $P_T=0$，该记录下的输入非负权全零，故分子没有丢失任何项。把 $x$ 的横向磁预测平方换成
$$
          \nu\!\left[Y_j(\eta)^2-
                      G(\eta,\eta)+G(\eta,\vartheta\eta)\right]
$$
再送光滑小概率窗 $\eta$ 到 $x$，误差在 (3) 中可去。理由是[横向高斯条件律](../fock/even.md#横向条件律)及[点预测的插值](../blocktilt/reservoir.md#在带内消掉横向平方)给真空律下的四阶逼近，(2) 再给输出下的二阶逼近。

先算多项式。用酉变换消去 (3) 中的 Walsh 坐标，得到零面乘 $F(X)^2$ 的物理反射内积。普通腿碰撞按[双相判别式的去碰撞](../fock/phase.md#反射预测)处理。按[混色分离磁链](../duplicate/mixed.md)，在含磁腿的连通表中 $\frac2\alpha D_{ej}$ 可用
$\mathord{:}X^2\mathord{:}-\mathord{:}Y_j^2\mathord{:}$ 代替。加回的横向平方消去第二项，并留下 $G(x-\vartheta x)$。不含磁腿的两枚二荷连通表减去这项高斯替代以后，留下
$$
       \frac{k(x-\vartheta y)}{\alpha^2}
            \operatorname{tr}\big[(ee^\top-jj^\top)(ee^\top-ll^\top)\big].
$$
两侧点始终以正间隙分开。于是纵轴 Wick 平方只需跨面缩并或接零面磁腿，加上前述常数后正是 $Z_x^2$。这给出 (1)。

对一般 $F$ 可先截断指数，再取极限。具体地，若 $B$ 是去掉有限项后的非负系数尾项，则 (2) 在 $p=2$ 时给
$$
             \|B(L)(ab)\|_2^2
             \le\|B(L)^2 a\|_2\,\|b\|_{L^4(a^2d\lambda)}^2 .
$$
右端第一个因子用零面实磁次高斯界在格距后随截断趋零。这样避免对带二荷的真指数直接作尾估计。高斯侧同样可以去掉截断。

## 单一面窗

令 $G(f,f)=1,\ p_x=G(x,f),\ h=G(x-\vartheta x)$。对 $F(\xi)=e^{t\xi}$，输出 $q_F(x,j)$ 的均值和方差依次趋于
$$
          h+4t^2p_x^2,\qquad
          2h^2+16t^2h p_x^2+2k(x-\vartheta x)/\alpha^2 .
$$
对 $F(\xi)=\xi^n$，均值和方差依次趋于
$$
          h+2n p_x^2,\qquad
          2h^2+8nhp_x^2-4n p_x^4+2k(x-\vartheta x)/\alpha^2 .
$$
后式将 $Z_x=p_x\xi+\zeta$ 分成独立两项，对标准高斯仅换权 $\xi^{2n}$ 即得。

输入与输出均值完全相同。对 $b=q(x,j)$，有恒等式
$$
 \mathbb E_{\zeta_F} b^2-\mathbb E_{\eta_F} q_F(x,j)^2
     =\frac{1}{2\|P\|_2^2}
        \int\sum_{S,S'} a_S\, (F(L)^2)_{SS'}\,a_{S'}
                    (b_S-b_{S'})^2\,d\lambda_0\ \ge0 ,
                                                                    \tag{4}
$$
$d\lambda_0$ 为横向先验。确实右端是给定 $T$ 独立抽取两次输入后的差平方均值的一半。特别对 $F(\xi)=\xi$，若 $x$ 固定且 $p_x\to0$，由[逐格双相翻转 (1)](flip.md#记号及结论)知 (4) 以 $O_{x,\epsilon}(p_x^{2/3-\epsilon})$ 趋零。因此这时**输入**在 $a L^2a$ 换权后的二阶矩也有确定极限 $3h^2+2k(x-\vartheta x)/\alpha^2$。对一般窗不能仅由 (1) 删掉 (4)。
