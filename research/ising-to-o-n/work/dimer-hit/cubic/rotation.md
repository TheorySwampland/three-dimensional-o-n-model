# 两个高斯副本的旋转与置换弧

## 闭合每条开路径

沿用[首根删点](first-delete.md)的归一化 $U=\mathbf1$，$A$ 逐项正。以下用 $z$ 表示实平移的半平方模，故 $z=-x$。仍写 $F,R,M,C$ 为该文在 $x=-z$ 处的量。特别地，实平移时
$$
 F(z)=\mathbb E\prod_{i\in S}\frac{|X_i+y|^2}2,\qquad z=|y|^2/2 .
$$
令 $T$ 为对 $R$ 的每条路径多乘 $L_\gamma$ 得到的矩阵，则 $C=\alpha R+zT$。

开路径把末点连回起点即得一个置换圈。在任意给定圈上，可以不剪弧，也可选任意一弧剪开，得到
$$
 F(z)=\sum_{\pi\in\mathfrak S_S} w_\pi(z),\qquad
 w_\pi(z)=\left(\prod_i A_{i,\pi(i)}\right)
           \prod_{D\text{ 为 }\pi\text{ 的圈}}
                    \left(\alpha+z\sum_{e\in D} A_e^{-1}\right).
                                                                    \tag{1}
$$
定义对称矩阵 $L$，
$$
     L_{ij}=\sum_{\pi:\,\pi(i)=j}w_\pi(z)
            = A_{ij} C_{ij}+z R_{ij}.
                                                                    \tag{2}
$$
第二个等号把所指的弧区分为剪去和保留。保留项正是对有向 $A_{ij}$ 的协方差微分再乘回弧权。特别地，
$$
      L\mathbf1=F\mathbf1,\qquad
      L_{ii}=(\alpha A_{ii}+z)F_{S\setminus i}.
                                                                    \tag{3}
$$
不含除法的多项式恒等式也适用于矩阵有零元的情形。

## 旋转

取独立同分布的两个副本 $X,X'$，给定正交单位向量 $e,e'$。置
$$
          Z_i=X_i+\sqrt{2z}\,e,\qquad
          Z_i'=X_i'+\sqrt{2z}\,e' .
$$
在复参数下平方照常用双线性内积。把第 $i$ 个标记改作
$(\cos\theta_i Z_i+\sin\theta_i Z_i')^2/2$，所得期望恰为
$$
              F_\theta(z)=
        \sum_\pi w_\pi(z)\prod_i\cos(\theta_i-\theta_{\pi(i)}).
                                                                    \tag{4}
$$
确实新协方差为 $A_{ij}\cos(\theta_i-\theta_j)$，而新均值两两内积为 $2z\cos(\theta_i-\theta_j)$。在 (1) 中每条弧不论剪去与否，都多同一因子。于是
$$
      F_{\epsilon v}(z)
          = F(z)+\epsilon^2 v^\mathsf T(L-F I)v+O(\epsilon^4).
$$

由 (3) 可见，一个保证[首根删点比较](first-delete.md#首根比较为何足够)的充分条件是
$$
             L(-x)\succeq0\quad\text{于 }0\le x<r_S .               \tag{5}
$$
事实上若某个 $r_{S\setminus i}<r_S$，在 $x=r_{S\setminus i}$ 处，$L_{ii}=0$ 而第 $i$ 行和严格正，不可能半正定。对这些点甚至只需在 $\mathbf1,e_i$ 张成的平面上半正定，或等价地 $n L_{ii}\ge F$，这里 $n=|S|$。(5) 尚未在一般图上证明。

## 公共方差上的封闭方程

置 $W=R'-T$，撇号表示对 $z$ 求导。令 $t$ 为[加入共同高斯](../flow.md#一次公共增量)的方差，点表示对 $t$ 求导。记 $\mathcal D_\alpha=z\partial_z^2+\alpha\partial_z$。有
$$
 \boxed{\qquad
   \dot W=\mathcal D_{\alpha+1}W,\qquad
   \dot L=\mathcal D_\alpha L-2zW .
   \qquad}                                                          \tag{6}
$$
为证明，允许各行分开平移 $y_i$，在微分后取 $y_i=y$。两个向量平移的混合 Hessian 为
$$
             \nabla_{y_i}\nabla_{y_j}^\mathsf T F
                                =R_{ij} I+T_{ij} y y^\mathsf T .
$$
当两次微分作用于同一条开路径时，留下两个指定端点的路径。作用于不同路径时，用一条权去掉的弧把两路接起来，得到 $T$。对上式按 $y$ 作热流，得到
$$
      \dot R=\mathcal D_\alpha R+T,\qquad
      \dot T=\mathcal D_{\alpha+2}T.
$$
故 $W$ 满足所述方程。$C$ 是协方差导数，故 $\dot C=\mathcal D_\alpha C$。在 (2) 中微分时还要对各弧权加公共方差，代入便得第二式。

(6) 可显式求解，
$$
 \begin{aligned}
 W_t&=\exp(t\mathcal D_{\alpha+1})W_0,\\
 L_t&=\exp(t\mathcal D_\alpha)L_0
                   -2t zW_t-t^2(z W_t'+\alpha W_t).
 \end{aligned}
$$
事实上 $z W_t'+\alpha W_t$ 满足 $\mathcal D_\alpha$ 热流，而
$(\partial_t-\mathcal D_\alpha)(zW_t)=-(zW_t'+\alpha W_t)$，直接微分即可验证。

## 两枚标记与一个符号障碍

在两点情形，令 $d=A_{12}$，$p_i=\alpha A_{ii}-x$。首根以前 $p_i\ge0$，而 $d\le A_{ii}$。$L$ 的两个特征值是 $F$ 与
$$
                        p_1p_2-\alpha d^2+2xd.
$$
若 $2x\ge\alpha d$，第二个值非负。其余情形取 $s=x/(\alpha d)$，用 $p_i\ge\alpha d-x$，得到下界
$\alpha d^2[(\alpha-1)(1-s)^2+s^2]\ge0$。故 (5) 在此成立。

即使 $N=5$，也不能直接要求 (6) 中的 $W$ 在首根以前半正定。取前两点方差一、协方差 $d$ 接近一，第三点与它们独立。置 $x$ 为前两点的首根，并取第三点方差 $x/\alpha$。则 $x$ 是整图首根。在 $z=-x$，
$$
        W_{11}=W_{22}=\alpha-x,\qquad W_{12}=d.
$$
这是因为 $R_{11}=(z+\alpha)(z+x)$，$R_{12}=d(z+x)$，而 $T_{12}=z+x$。当 $d$ 趋于一时 $\alpha-x$ 趋于 $\sqrt{\alpha+1}-1<1$，所以这个二阶块已有负方向。稍微退到首根以前仍然如此，也允许再作小扰动使协方差逐项正。
