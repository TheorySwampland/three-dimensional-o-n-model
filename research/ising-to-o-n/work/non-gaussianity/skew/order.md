# 按磁势的大小比较整套块符号矩

**研究推导，待复核。** 继续[端点超调和](endpoint.md)的 W、可积牛顿纪录、三维最近邻周期磁化率端点 $\beta_*$ 和极限次序。把旋转所乘的第一色磁窗换成任意奇数枚第一色磁窗的乘积。这样 (1) 的端点导数能在所有非负磁源下一起使用。

## 结论

三分量时令
$$
     K_R(a_1,\ldots,a_{2j})=
           \widehat{\prod_{i=1}^{2j} X_R(a_i)}
$$
为给定第一色绝对值和 FK 开边后的均值。四分量时给定 $\{X,Z\}$ 两轴的逐点平方和，对该角图取均值。$a_i$ 是非负光滑紧支窗。沿共同子列记极限为 $K$。令 $V=\phi(K_1,\ldots,K_m)$，其中各 $K_j$ 可为任意上述固定阶数的矩，$\phi$ 是有界连续逐坐标不减函数。记
$$
        \mathcal E_u=\exp\left(X(u)-\tfrac12(u,u)_G\right),
             \qquad G(x)=1/|x|,\qquad \mathcal L=G^{-1}.
$$
则对非负光滑紧支磁源 $u_1,u_2$，
$$
  \boxed{\qquad
       G*u_1\le G*u_2\qquad\Longrightarrow\qquad
            \mathbb E[\mathcal E_{u_1} V]
                       \le \mathbb E[\mathcal E_{u_2} V] .
                  \qquad}                                           \tag{1}
$$
这里比较的量在格点上都用**零场**定义，改变的是实际磁场与这些条件读数的联合律。不把格点帽号改为带外场的条件均值。

## 连实际磁场一起独立

三分量取 $X$ 为第一块，四分量取 $X,Z$ 为第一块。有
$$
       \big((K_j)_{j\le m},X\big)
                    \ \perp\!\!\!\perp\
                      \text{另一块的整套磁高斯}.
$$
先证所有 $K_j$ 共同独立于另一块。每一份上述条件偶矩都不减。第一色开块时，在每个端点表上符号平均是所有块内标签数均偶的指示，增加开边只合并块。四分量的第一角图用 Ginibre，把实色单项式展开为余弦的非负和。于是[与外面两色独立](endpoint.md#与外面两色的独立)的证明原样适用，决定 Lipschitz 上界的线性组合中允许每个 $K_j$ 有不同阶数。再将任意实色 $X$ 窗的乘积乘入，给定所用资料时奇矩消失，偶矩就是另一枚 $K_j$。故对任意有界连续 $\psi(K)$，和两侧磁多项式 $P,Q$ 有
$$
        \mathbb E[\psi(K)P(X)Q]
                      =\mathbb E[\psi(K)P(X)]\mathbb E Q.
$$
极限中的 $X$ 和外色磁场本身都是高斯。对有界 $\psi$ 以二阶逼近两侧磁测试，得到联合独立。另一块的真实磁场测试不要求同轴。

## 任意奇数根的旋转

令 $P(X)=\prod_{j=1}^k X(a_j)$，$k$ 为奇数，$P_j$ 删除第 $j$ 根。先取 $\phi$ 光滑、有界、逐坐标不减。在有限图上，以 $P(X)Y(g)$ 乘共同 $X,Y$ 旋转分部，$g\ge0$。所有磁窗都用格点版本。
用[只压低第二色](endpoint.md#只压低第二色)的 $w,L_R,b$，以 $T_R(w)=m_R^{-1}\sum_i w(i/R)X_iY_i$ 记实际张量。分部后保留
$$
 \begin{split}
   &\mathbb E\left[
      V_R b(L_R)\left(P(X)X(g)-\sum_j P_j(X)Y(a_j)Y(g)\right)\right]\\
   &\qquad\qquad+
       \frac1\alpha\mathbb E
         [V_R b'(L_R)P(X)Y(g)T_R(w)]\ \ge0 .                      \tag{2}
 \end{split}
$$
确实旋转在 $L_R$ 上给 $-T_R(w)/\alpha$。在 $V_R$ 上的贡献非负。连续部分中，每个角导数的系数为给定当前状态的
$\widehat{P(X)\sigma_i}\,\widehat{Y(g)\tau_i}$，
两枚符号矩均非负，$\sigma_i,\tau_i$ 为本点两色的块符号。第三色保持不动，$V_R$ 随角增加不减。若用第一色开块，在一条闭边的开放差上，[跳率的计算](../reconnect/rotation.md#跳率)把第一枚符号矩换成强制两端同号后的均值并乘同号概率，符号仍非负。第二色边表不进入 $V_R$。这只用了分部时的符号，不要求在全过程构造新的动力学。

按[端点估计 (3)](endpoint.md#只压低第二色)先取极限，再将 $b$ 换为负指数。以 $G_w=(\mathcal L+w)^{-1}$ 写倾斜后的 $Y$ 协方差。由上节联合独立，第二项中的 $Y$ 腿可直接与 $Y(g)$ 收缩，第一项中同理。
于是对 $h_w=G_w g$ 有
$$
     \mathbb E\left[V\left(
          P(X) X(\mathcal L h_w)
             -\sum_j P_j(X)\int a_j h_w
                              \right)\right]\ge0.
$$
如[用大势留下 Laplace](endpoint.md#用大势留下-laplace)，取 $w=L\rho$ 并整体乘 $L$，再送 $L\to\infty$。这允许将 $h_w$ 换成任意非负光滑紧支函数 $h$。在这条不等式中只留下 $V$ 本身，故可对 $\phi$ 作光滑卷积后取极限，恢复连续有界逐坐标不减的假设。

## 沿非负磁源积分

令所有 $a_j=u\ge0$，除以 $k!$ 对全部奇数 $k$ 相加。极限中有普通高斯的全部磁指数矩，故可交换求和。$X$ 在保留 $V$ 后仍可整体反号，由此有
$$
        \mathbb E[V\mathcal E_u
                       (X(\mathcal L h)-\textstyle\int u h)]\ge0.
                                                                    \tag{3}
$$
这正是 $\mathbb E[V\mathcal E_u]$ 在 $\mathcal L h$ 方向的一阶导数。没有要求该方向本身为正。

取 $h=G*(u_2-u_1)\ge0$。虽不必紧支，仍属 $\dot H^1$，可在 (3) 中使用。确实它在远处为 $O(|x|^{-1})$，梯度为 $O(|x|^{-2})$，乘半径 $R$ 的非负光滑截断时在 $\dot H^1$ 中收敛，相应的 $\mathcal L h$ 在磁窗范数中收敛。对 $u=(1-s)u_1+s u_2$ 沿 $0\le s\le1$ 积分即得 (1)。
