# 一个共同高斯方向下的整体矩阵比较

**研究推导，待复核。** 沿用[两种开路权](../onset/slot.md#两种开路权)的 $P,H$，只用有限矩阵，允许任意实 $\alpha\ge1$。给定
$$
       G=\operatorname{diag}d+u u^\top,\qquad d_i,u_i\ge0,\quad G_{ii}>0 .
$$
真空圈始终用 $G$。开路矩阵 $F$ 的非对角元为 $v_i v_j$，其中 $0\le v_i\le u_i$。对角不参与开路。则
$$
 \boxed{\quad
 H(F)(I+v v^\top H(F))^{-1}
       \succeq H(G)(I+u u^\top H(G))^{-1}\succeq0 .
       \quad}                                                       \tag{1}
$$
特别若 $F=(G^{-1}+T)^{-1}$，$T=\operatorname{diag}t\ge0$，就有[矩阵猜想 (2)](../onset/slot.md#两种开路权)。这里完全不要求各点剂量相同。确实，令 $a_i=(1+t_i d_i)^{-1}$，则
$$
    F=\operatorname{diag}(a_i d_i)+v v^\top,\qquad
    v_i=\frac{a_i u_i}{(1+\sum_j t_j a_j u_j^2)^{1/2}} .
$$
只需将 (1) 取逆，再移项并用 $G-F\succeq u u^\top-v v^\top$。为处理退化，写 $K_1,K_2$ 为 (1) 左端和中间两项。在
$$
        (K_1+\epsilon I)^{-1}-v v^\top
            \preceq (K_2+\epsilon I)^{-1}-u u^\top+(G-F)
$$
中，小 $\epsilon>0$ 时左边正定，因为 $v^\top K_1 v<1$。再取逆送 $\epsilon\downarrow0$，左边的逆趋于 $H(F)$，右边的逆趋于 $H(G)(I+(G-F)H(G))^{-1}$。若 $G$ 奇异，可把加势写作 $(I+GT)^{-1}G$，由连续性取极限。

在 $u_i=0$ 的行，$H$ 的对角元为 $(\alpha d_i)^{-1}$，其它元为零，可以先去掉。其余行把 $G,F$ 的 $ij$ 元同时除以 $u_i u_j$，则 $H$ 的 $ij$ 元同时乘 $u_i u_j$。故以下取 $u=\mathbf1$、$v=w\in[0,1]^I$。为避免端点退化先取所有 $d_i>0$，最后按连续性放开。

## 添一个变量读出开路

取独立随机变量 $X,Y$，分别为率一、形状 $\alpha,1$ 的 Gamma 变量。记 $m_i=\alpha d_i$，定义
$$
       P=P(I)=\mathbb E\prod_{i\in I}(X+m_i),\qquad
       \Phi_w=\mathbb E\prod_{i\in I}(X+m_i+w_i^2Y),\qquad
       D_{ii}=P(I\setminus\{i\})/P .
$$
这里 $D$ 是对角阵。第一式是 $\alpha$ 积和式的直接展开。凡使用某个 $d_i$ 必在该点取不动点，其余 $k$ 个点用全一矩阵，置换权之和为 $\alpha(\alpha+1)\cdots(\alpha+k-1)=\mathbb E X^k$。

写 $H_w=H(ww^\top)$，对 $m_i$ 微分记下标。则
$$
 \begin{aligned}
   H_w(i,i)&=D_{ii},\quad
   H_w(i,j)=w_i w_j\,(\Phi_w)_{ij}/P \quad(i\ne j),\\
   (H_w w)_i&=w_i\,(\Phi_w)_i/P,\qquad
                1+w^\top H_w w=\Phi_w/P .
 \end{aligned}                                                      \tag{2}
$$
第二项中，路径端点分别给 $w_i,w_j$，指定 $k$ 个内部点后每点给 $w_l^2$，次序数 $k!$ 恰是 $\mathbb E Y^k$。后两项允许分别挑出另一个端点及两端，也可由 $\mathbb E[\partial_Y p(Y)]=\mathbb E[p(Y)]-p(0)$ 得出。

由 (2) 且 $(\Phi_w)_{ii}=0$，
$$
 \boxed{\quad
     K_w=H_w(I+ww^\top H_w)^{-1}
        =D+\frac{\Phi_w}{P}\operatorname{diag}w\,
                    (\nabla_m^2\log\Phi_w)\operatorname{diag}w .
       \quad}                                                       \tag{3}
$$
在 $w=\mathbf1$ 时，$X+Y$ 的律是 $X$ 的律乘 $X/\alpha$。因此 $H_{\mathbf1}$ 除了对角以外，等于 Gram 矩阵
$$
       \frac1{\alpha P}\mathbb E
             \left[X\prod_i(X+m_i)\, b b^\top\right],
                   \qquad b_i=(X+m_i)^{-1}.
$$
后者对角不超过 $D_{ii}$，故 $H_{\mathbf1}\succeq0$，也有 $K_{\mathbf1}\succeq0$。

## 一元积分中的曲率

将 $X,Y$ 换成 $r=X+Y,\ p=X/(X+Y)$。直接换元后，$r$ 服从率一、形状 $\alpha+1$ 的 Gamma 律，$p$ 独立，密度为 $\alpha p^{\alpha-1}$ 于 $(0,1)$。记
$$
       c_i=p+(1-p)w_i^2,\qquad
       M_c(r)=\frac{r^\alpha e^{-r}}{\Gamma(\alpha+1)}
                      \prod_i(m_i+c_i r),\qquad P_c=\int_0^\infty M_c(r)\,dr .
$$
于是 $\Phi_w=\mathbb E_p P_c$。对任意实方向 $z$，有
$$
        -\Phi_w\partial_z^2\log\Phi_w
               \le\mathbb E_p[-P_c\partial_z^2\log P_c] .           \tag{4}
$$
这是对一阶导数平方项用 Cauchy。$w=\mathbf1$ 时取等。

下面用精确的变分式。下确界取 $v\in C_c^\infty(0,\infty)$，
$$
  -P_c\partial_z^2\log P_c
   =\inf_v \int M_c(r)
          \left[(v')^2+\frac{\alpha v^2}{r^2}
                +\sum_i\frac{(z_i-c_i v)^2}{(m_i+c_i r)^2}\right]dr .
                                                                    \tag{5}
$$
事实上写 $B=-\log M_c$、$S=\sum z_i/(m_i+c_i r)$。左端等于
$\int M_c\sum z_i^2/(m_i+c_i r)^2-P_c\operatorname{Var}_{M_c/P_c}(S)$。对 $A v=v'-B'v$ 有 $\int M_c A v=0$，且
$$
   \int M_c (A v)^2=\int M_c [(v')^2+B''v^2],\qquad
   \int M_c S A v=-\int M_c S'v .
$$
这些 $A v$ 在均值为零的二阶空间稠密，因为任意正交向量的分布导数为零。故可用 $\inf_v\int M_c[(A v)^2-2S A v]$ 表示负方差项。代入 $B''$ 和 $S'$ 即为 (5)。

## 同一个试函数

固定实列 $f$，在 (4) 取 $z_i=w_i f_i$。对每个 $p$ 用同一个 $v$ 上控 (5)。固定 $r>0$，以下也用 $v$ 表其在 $r$ 的值。令
$$
 s_i=\frac r{m_i+r},\qquad a_i=1-s_i+s_i c_i,\qquad
 Q=\prod_i a_i,\qquad Q_i=\prod_{j\ne i} a_j.
$$
$M_c=Q M_{\mathbf1}$。只需证明
$$
 \mathbb E_p Q\left[\alpha v^2+
          \sum_i\frac{s_i^2}{a_i^2}(w_i f_i-c_i v)^2\right]
   \le \alpha v^2+\sum_i s_i^2 (f_i-v)^2 .                         \tag{6}
$$
因为 $(v')^2$ 项只需 $Q\le1$，(6) 的两边乘 $M_{\mathbf1}(r)/r^2$ 并积分，再对 $v$ 取下确界，就得到
$$
       -\Phi_w\partial_{w f}^2\log\Phi_w
                           \le-\Phi_{\mathbf1}\partial_f^2\log\Phi_{\mathbf1}.
$$
这里 $w f$ 指逐项乘积。按 (3) 正好是 (1)。

由 $Q(1)=1$ 及分部积分，
$$
    \alpha\,\mathbb E_p(1-Q)=\mathbb E_p[pQ']
              =\sum_i s_i(1-w_i^2)\,\mathbb E_p[p Q_i] .
$$
因此在 (6) 左边用 $a_i\ge c_i$，右边平方项用 $Q_i\le1$、另有 $s_i^2\le s_i$，只需逐个下标证
$$
 \mathbb E_p Q_i
  \left[\frac{(w f-c v)^2}{c}-(f-v)^2-p(1-w^2)v^2\right]\le0 ,
                 \quad c=p+(1-p)w^2 .                              \tag{7}
$$
这里 $w,f$ 表该下标的实数。括号内为
$$
      -(1-w^2/c)f^2+2(1-w)fv-(1-w^2)v^2 .
$$
$w=0,1$ 直接成立。对 $0<w<1$，以 $Q_i$ 倾斜的 $p$ 密度递增，因为 $\alpha\ge1$。故
$$
    \frac{\mathbb E_p[Q_i w^2/c]}{\mathbb E_p Q_i}
            \le\int_0^1\frac{w^2\,dp}{p+(1-p)w^2}
            =\frac{2w^2\log(1/w)}{1-w^2}
            \le\frac{2w}{1+w}.
$$
最后一步用 $\log(1/w)\le1/w-1$。代回后，(7) 左边至多
$-(\mathbb E_p Q_i)(1-w)(f-(1+w)v)^2/(1+w)$。这就证明 (6)。

若多个互不相连的块各自有一份共同方向，可逐块应用。一般逆 $M$ 矩阵可能有多个重叠的方向。特别是[同时逼近各点固定半径](../onset/slot.md#一套高斯槽同时读两份二点)时，同一顶点的各个重复槽还共享其局部对角变量。本页没有将这种重复自动归入一个共同方向。
