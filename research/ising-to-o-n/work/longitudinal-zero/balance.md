# 旋转横向记录后的四项非负二次式

以下只用有限图与有限次高斯记录。将一根空横轴旋到另一根空横轴，每次的角速度可以依赖此前已读的资料。全部记录完成后允许再根据记录改选每点的角坐标。利用实场方向与第一根横轴之间的两次分部积分，二次项可以精确分成四个非负量。

## 实场与记录

取有限铁磁单位球面图，实轴 $T$ 上有场 $h_i\ge0$，两根正交横轴 $Y,Z$ 无场。其余轴允许有实场，边作用为 $J_{ij}s_i\cdot s_j$，$J_{ij}\ge0$。轴名也表示相应自旋坐标。令
$$
 K_{ij}=\mathbb E Y_iY_j,\qquad
 \Gamma(\lambda)=\tfrac12\sum_{ij} h_i h_j K_{ij}(\lambda_i-\lambda_j)^2 ,
$$
$\lambda$ 是确定的实点权。例如同一轴上的两端场 $h=b(L+R)$ 取 $\lambda=0,1$ 分别在左、右端，就有 $\Gamma(\lambda)=b^2 L^{\mathsf T}K R$。允许在另一轴加上[齐次中间场](../ising-ii/prism/uniform.md)。

令 $\mathcal Z$ 表示给定全部 $Z$ 坐标。置
$$
   m_i=\mathbb E(T_i\mid\mathcal Z),\qquad
   M_{ij}=\mathbb E(T_iT_j-Y_iY_j\mid\mathcal Z),\qquad
   D=mm^{\mathsf T}-M .
$$
此处有
$$
         0\le m_i\le1,\qquad M_{ij}\ge0,\qquad D\succeq0 .
                                                                         \tag{1}
$$
前两式可再给定 $T,Y$ 以外的自旋，按圆周平面荷展开。第三式是固定 $Z$ 后 $T+\mathrm iY$ 同号荷变量的对数 Hessian 非正。具体地，给定 $Z$ 后余下各点为固定半径的球面，允许各点半径不同，边强与场相应缩放。在 $T,Y$ 平面使用[平衡稳定逼近](../continuity/cone-source.md#平面荷的逼近系数)。将负荷变量取倒数并清分母所得齐次稳定多项式在正象限沿任意实方向的对数二阶导数非正，因为沿正方向双曲，在正点沿任一实方向的限制只有实根。固定负荷后把两类荷都取 $h_i/2$，只对正荷作方向微分，给出 (1)，零场点由连续性处理。这里使用的是固定 $Z$ 后的整个积分。

取预先指定的有限记录序列，记录 $k$ 作用于 $i=i(k)$，精度 $\tau_k>0$。写
$$
      O_k=\tau_k Z_i+B_k,\qquad B_k\sim N(0,\tau_k)
$$
所有 $B_k$ 彼此独立且与自旋独立。$v_k$ 是此前记录的任意有界可测函数，$w_i$ 是全部记录的任意有界可测函数。令
$$
 \begin{aligned}
    c_i(w)&=\sum_j J_{ij}(w_i-w_j) Z_j,\\
    g_i&=c_i(w)-\sum_{k:i(k)=i}(v_k-w_i)B_k,\\
    R&=\sum_i h_i(\lambda_i-w_i)Z_i +m^{\mathsf T}g .
 \end{aligned}                                                         \tag{2}
$$

## 恒等式

有
$$
 \boxed{\begin{aligned}
       \Gamma(\lambda)+\mathbb E R^2
          =\mathbb E\bigg[
                &\sum_i h_i m_i(\lambda_i-w_i)^2
                    +\sum_{i<j}J_{ij} M_{ij}(w_i-w_j)^2\\
                &+\sum_k M_{i(k),i(k)}\tau_k(v_k-w_{i(k)})^2
                    +g^{\mathsf T}Dg\bigg].
 \end{aligned}}                                                        \tag{3}
$$
右侧四项均非负。还记 $G=\sum h_i\lambda_i Z_i$，$\mathcal O=\sigma(O_k:k)$，则
$$
 \begin{aligned}
    \mathbb E[R\mid\mathcal O]
       &=\mathbb E\left[G-\sum_k m_{i(k)}v_k B_k\mid\mathcal O\right],\\
    \mathbb E[m_i R-(Dg)_i\mid\mathcal O]
       &=\mathbb E\left[m_iG-\sum_k M_{i,i(k)}v_k B_k\mid\mathcal O\right].
 \end{aligned}                                                         \tag{4}
$$
特别右边完全不用 $w$。各取有限个记录的初段并用同一可预见规则 $v$，则 (4) 的两行都是关于记录的鞅，因为乘 $v_k B_k$ 的系数中 $m,M$ 都只读自旋。

### 改变记录的轴

对实参数 $\delta$，用以下条件均值取代第 $k$ 步高斯记录的原条件均值，
$$
            \tau_k\big[\cos(\delta v_k) Z_i-\sin(\delta v_k)Y_i\big],
                \qquad i=i(k).
$$
$v_k$ 始终按已读的数值选择。这是归一的条件概率核，所以不改变自旋边缘。考察
$$
           F_\delta=\sum_i h_i
                 [\cos(\delta\lambda_i)Y_i+\sin(\delta\lambda_i) Z_i].
$$
不论怎样选择记录，由 $Y,Z$ 整体旋转不变，
$$
               \mathbb E_\delta F_\delta^2
                        =h^{\mathsf T}K h-\delta^2\Gamma(\lambda)
                                                         +O(\delta^4).
                                                                         \tag{5}
$$

现在**先固定所有记录数值**，在自旋的积分内换元，把 $Y_i,Z_i$ 分别换成
$$
    Y_i\cos(\delta w_i)-Z_i\sin(\delta w_i),\qquad
    Y_i\sin(\delta w_i)+Z_i\cos(\delta w_i).
$$
参考球面体积不变，$T_i$ 不动。新 $F_\delta$ 中角速度变成 $\lambda_i-w_i$，记录角速度变成 $v_k-w_i$。因此零点处
$$
 F_0=h\cdot Y,\quad F_0'=q:=\sum_i h_i(\lambda_i-w_i)Z_i,\quad
 F_0''=-\sum_i h_i(\lambda_i-w_i)^2Y_i.
$$
令 $A,C$ 分别是换元后联合对数密度在零点的一、二阶导数。由边作用及高斯似然，
$$
 \begin{aligned}
 A&=g\cdot Y,\\
 C&=-\sum_{i<j}J_{ij}(w_i-w_j)^2(Y_iY_j+Z_iZ_j)\\
  &\hspace{8mm}-\sum_k(v_k-w_i)^2
                        (Z_i B_k+\tau_kY_i^2),\qquad i=i(k)
                                           \ \text{在最后一和中}.
 \end{aligned}                                                         \tag{6}
$$
因每次是固定记录后作积分换元，所有有限步可测控制均无需作参数微分。有限图及有界控制允许在零点附近用多项式乘高斯指数的一致可积上界。

### 两次分部积分

记 $\mathcal R$ 为整体转角，$\mathcal R Y_i=T_i$，$\mathcal R T_i=-Y_i$，其余轴不动。在 $\delta=0$ 的联合律下，对任何光滑自旋读数 $V$，
$$
  \mathbb E[F_0 V\mid\mathcal Z,\mathcal O]
                   =\mathbb E[\mathcal R V\mid\mathcal Z,\mathcal O].
                                                                         \tag{7}
$$
也允许乘任意只用 $Z$ 或记录的有界因子。于是
$$
 \mathbb E F_0^2 V=\mathbb E[(h\cdot T)V]+\mathbb E\mathcal R^2 V .
$$
取 $V=A^2+C$。上式第一项为零，因为 $h\cdot T$ 在换元前后相同，按改变后的记录机制积分，其均值与 $\delta$ 无关。由 (6)，
$$
  \tfrac12\mathbb E\mathcal R^2(A^2+C)
       =\mathbb E\left[
           g^{\mathsf T} M g-\sum_{i<j}J_{ij}M_{ij}(w_i-w_j)^2
              -\sum_k \tau_k M_{i(k),i(k)}(v_k-w_{i(k)})^2\right].
$$
(5) 左侧的 $\delta^2$ 系数还含
$$
         \mathbb E\big[(F_0')^2+F_0 F_0''+2 F_0F_0'A\big]
           =\mathbb E\left[q^2-\sum_i h_i m_i(\lambda_i-w_i)^2
                                           +2q\, m^{\mathsf T}g\right].
$$
两式相加，利用 $q^2+2q m^{\mathsf T}g+g^{\mathsf T}M g=R^2-g^{\mathsf T}Dg$，得到 (3)。

对 $F_\delta$、$T_iF_\delta$ 分别乘上任意记录测试，只取一阶导数。用 (7) 后，给定记录的两个读数依次为
$\mathbb E[q+m^{\mathsf T}g\mid\mathcal O]$、
$\mathbb E[m_i q+(Mg)_i\mid\mathcal O]$。再用 $w=0$ 重算一次，得到 (4)。

## 角流试验

令 $f_i$ 在 $h_i>0$ 处等于 $\lambda_i$。在同一批记录上用确定速度 $v'_k=f_{i(k)}$、$w'_i=f_i$ 极化 (3)。则有
$$
 \boxed{\quad
   \Gamma(\lambda)=\mathbb E\!\left[
        \sum_{i<j}J_{ij} M_{ij}(w_i-w_j)(f_i-f_j)
            -\sum_i\big(m_i R-(Dg)_i\big)c_i(f)\right].
       \quad}                                                         \tag{8}
$$
这是测量角流的一阶形式。对任意 $w$，若希望第二项小，不能仅用 (4) 的鞅均值代入，因为 $c_i(f)$ 读实际 $Z$。例如只取确定速度 $v_k=w_i=f_i$，就得到
$$
        \Gamma(\lambda)+\mathbb E(m\cdot c(f))^2
                 =\sum_{i<j}J_{ij}\mathbb E M_{ij}(f_i-f_j)^2
                                     +\mathbb E[c(f)^\top D c(f)] .
$$
在[显著传输的齐次场](../infrared/hodge.md#两个不同平面的整体旋转)改用两端同向 $a e_X+b e_T$ 时，$M_{ij}$ 的平均是 $\langle T_i T_j-Y_iY_j\rangle$。它在中段邻边有 $\mathbb E M_{ij}\le \mathbb E m_i$，用 (1) 即足够。因而若 $\mathbb E R^2=O(\Gamma)$，在斜率 $O(1/n)$ 的过渡上，(8) 第一项可由 Cauchy 控制到 $o(\Gamma)$。第二项还含记录外的连续自旋，仍需估计。
