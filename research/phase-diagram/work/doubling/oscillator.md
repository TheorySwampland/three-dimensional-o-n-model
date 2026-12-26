# 有序柱在宽度倒数能级的完整谱

研究推导，待复核。取[固定长宽比亲和度](affinity.md)的零场有序点，固定 $2\le N<\infty$，偶宽 $L$，正方形周期横截面，先取无限时间真空。用 $P$ 表示真空转移，能量算子为 $-\log P$。以下分辨与 $1/L$ 同阶的全部低能量，包含随宽度增长的内部类型。与[面积时间的球面热半群](even.md#传到迹范数)相比，还看得到首球谐以外的整个振子谱。

## 记号及结论

令 $G=O(N)$，$H=O(N-1)$ 是固定单位方向 $e$ 的稳定子。对 $G$ 的复不可约酉表示 $R$，用[内部类型的次数](degree.md) $n(R)$ 和二次 Casimir 值 $C_R$。具体地，$X_{ij}$ 为坐标平面单位速度转动生成元，
$$
          C_R I=-\sum_{i<j}dR(X_{ij})^2,\qquad
          \alpha_{R,L}=\frac{C_R}{2\rho L}.
$$
这里 $\rho$ 为体刚度。和式与表示对易，故是标量。球谐 $\mathcal H_q$ 的值为 $q(q+N-2)$，由单位球面 Laplace 算子即得。按 $G$ 及横向平移同时分解
$$
          \mathcal H_L=\bigoplus_{R,p} R\otimes M_{R,p,L},
                        \qquad P=\bigoplus_{R,p} I_R\otimes P_{R,p,L}.
$$
$p$ 是横动量，以格频整数标号，代表取在 $[-L/2,L/2)^2$。以下重数均在 $M_{R,p,L}$ 中数，故不再另乘 $\dim R$。记 $E$ 遍历 $-\log P_{R,p,L}$ 的特征值。

设 $W=\mathbb C^{N-1}$ 为 $H$ 的标准表示。对每个有限支撑的非负整数表 $\mathbf a=(a_k)_{k\in\mathbb Z^2\setminus\{0\}}$，置
$$
 \begin{gathered}
       \Omega(\mathbf a)=2\pi\sum_{k\ne0}|k|a_k,\qquad
       p(\mathbf a)=\sum_{k\ne0}k a_k,\\
       V(\mathbf a)=\bigotimes_{k\ne0}\operatorname{Sym}^{a_k}W,
       \qquad m_R(\mathbf a)=\dim\operatorname{Hom}_{H}(R|_H,V(\mathbf a)).
 \end{gathered}
$$
空表给出零能量和零横动量。对任意固定 $D>0$ 和正整数 $r$，
$$
 \boxed{\quad
       \operatorname{Tr} P_{R,p,L}^{rL}
          = e^{-r\alpha_{R,L}}\!
             \sum_{\mathbf a:\,p(\mathbf a)=p}
                         m_R(\mathbf a)e^{-r\Omega(\mathbf a)}+o(1).
       \quad}                                                       \tag{1}
$$
误差对 $n(R)\le D\sqrt L$ 及全部 $p$ 一致。也可以在两边同时对动量求和，误差仍为 $o(1)$。

因此在任一端点避开振子能量的固定有界区间上，
$$
 \boxed{\qquad
        L E-\alpha_{R,L}\quad\text{趋于}\quad
           \Omega(\mathbf a)\quad
              \text{带重数 }m_R(\mathbf a),\quad p(\mathbf a)=p.
       \qquad}                                                      \tag{2}
$$
具体含义是，每个振子能量的充分小固定邻域在大宽度后都有所写的**确切整数重数**，位置误差为 $o(1)$，其余无谱。仍在上述次数和动量范围内一致。对任意固定 $C$，只须取 $D=D(C,\beta,N)$ 充分大，便覆盖 $LE\le C$ 的全部谱。这里移动了 $\alpha_{R,L}$ 再取窗口；未声称未经移动的某条阈值恰好切过一列近邻能级时，仍可由主项判别阈值两边。

### 不变空间与首个非角向能级

* 对内部不变子空间，除真空外的首能量 $\delta_{\mathrm{inv},L}$ 满足
  $$
                     L\delta_{\mathrm{inv},L}\longrightarrow4\pi .
  $$
  $4\pi$ 附近的总重数为十，零横动量重数为二。确实一个振子为 $W$，无不变向量。两个振子给一份内积，最小能量由四个单位格向量中取可重的无序对得到，零动量限于两对相反向量。$N=2$ 时 $H=O(1)$，$W$ 是反号，计数相同。
* 对每个 $1\le q\le D\sqrt L$ 的球谐类型，空表给一份首副本，去掉首副本后首个能量为
  $$
           E=\frac{q(q+N-2)}{2\rho L^2}+\frac{2\pi+o(1)}{L}.
  $$
  该簇有四份，动量分别为四个单位格向量。因为 $\mathcal H_q|_H$ 含平凡型及 $W$ 各一次。存在性可直接取 $e$ 方向的轴对称球谐及其沿转动所得导数，重数至多一见下节。若把 $LE$ 限制在固定区间，尚可出现其它内部类型，统一由 (2) 取数。

## 稳定子上的分解

每个 $R|_H$ 都无重数。给一个证明。每个 $g\in G$ 都可由 $H$ 的某个元素共轭到 $g^{-1}$。事实上在实正交的转动平面逐一取固定 $e$ 在该平面投影的反射，投影为零时任取直线反射，在实特征值 $\pm1$ 的子空间取恒等。于是 $G$ 上按 $H$ 共轭不变的函数都在取逆下不变。它们的卷积仍属此类，取逆使卷积次序颠倒，所以该卷积代数交换。在 $R$ 上，这些函数的 Fourier 变换遍历与 $H$ 对易的全部矩阵，由矩阵元正交性后再按 $H$ 共轭平均即得。因此 $R|_H$ 无重数。

记 $S$ 为 $H$ 的不可约表示，$d_S=\dim S$，$S\prec R$ 表示它出现在 $R|_H$。在有 $S$ 时以 $A_{R,S}(g)$ 表示 $R(g)$ 在该副本上的压缩，算子范数至多一。对 $h\in H$，
$$
                  \chi_R(g h)=\sum_{S\prec R}
                              \operatorname{tr}(A_{R,S}(g) S(h)).
                                                                    \tag{3}
$$
下文对大 $R$ 积分时不能直接用 $\dim R$ 去乘亲和度的误差。

## 先在稳定子上积分

令 $y_L$ 为横向平移。记 $\mathcal U(g,y_L)$ 为对[两层归一化核](affinity.md#结论)的第二层变量作用的酉表示。取 $\xi_e$ 和 $U=U_r$ 如该文，$\|U\|_{L^2(\xi_e)}=1$。于是
$$
           I(g,y_L)=\langle U,\mathcal U(g,y_L)U\rangle
                           = I_{r,L}(e,g\tau_{y_L}).
$$
因 $U$ 实值，在内积中可按逆变换作用。记 $\mathcal Q_S$ 为 $\mathcal U(h,0)$ 的 $S$ 型投影。对任意两向量 $v,w$，由矩阵元正交性，
$$
   \left|\int_H\overline{\operatorname{tr}(A S(h))}
                   \langle v,\mathcal U(h,0)w\rangle\,dh\right|
                  \le\frac{\|A\|}{d_S}\|\mathcal Q_S v\|\|\mathcal Q_S w\|.
                                                                    \tag{4}
$$
取 $w=U$，$v=\mathcal U(g,y_L)^* U$。所以把 (3) 的任一子和乘 $I(gh,y_L)$ 后对 $h$ 积分，其绝对值至多一。若只取 $S$ 在集合 $\mathcal T$ 外的部分，更可用
$$
                   \left(\sum_{S\notin\mathcal T}
                                       \|\mathcal Q_S U\|^2\right)^{1/2}.
                                                                    \tag{5}
$$
这些质量对 $L\to\infty$ 是紧的。事实上
$$
      \|\mathcal Q_S U\|^2
                  = d_S\int_H \overline{\chi_S(h)} I(h,0)\,dh .
$$
写
$$
     \mathcal F_r(h,y)
        =\prod_{k\ne0}\det(I-e^{-2\pi r|k|}e^{2\pi\mathrm i k\cdot y}h)^{-1}
        =\sum_{\mathbf a}
           e^{-r\Omega(\mathbf a)}e^{2\pi\mathrm i p(\mathbf a)\cdot y}
                                      \chi_{V(\mathbf a)}(h).
$$
这是对称幂的生成函数，级数绝对一致收敛，$\mathcal F_r(1,0)=e^{dB_r}$，$d=(N-1)/2$。由[亲和度 (3)](affinity.md#结论)，$I(h,0)\to e^{-d B_r}\mathcal F_r(h,0)$。所得各 $S$ 型极限质量的和为一，证明紧性。

还有对 $|ge-e|$ 的一致衰减。在 $U$ 内截到 $|n(v')-e|<|ge-e|/3$，其中 $v'$ 表示第二层自旋。两份都截后，$I(gh,y_L)$ 的这种内积对每个 $h$ 恒为零，因为两支方向支撑分离。截去部分的范数至多为 $C_r e^{-c_r L|ge-e|^2}$，见[定向层差](affinity.md#首层定向的低频律)。故仍由 (4) 及 Cauchy，(3) 的任一子和乘亲和度后对 $h$ 积分，绝对值至多为
$$
                           C_r e^{-c_r L|ge-e|^2}.                   \tag{6}
$$
当 $ge=e$ 时直接用一。上述截断用于内积的两份，积分前先减掉两份都截后的零函数，所以不需要逐点界住任何大特征标。

## 方向的高斯积分

由正交性，在当前 $R$ 的重数空间上保留横向平移的迹为
$$
   \sum_p e^{2\pi\mathrm i p\cdot y_L/L}\operatorname{Tr}P_{R,p,L}^{rL}
       =\Theta_r \int_G\overline{\chi_R(g)} I(g,y_L)\,dg ,
                                                                    \tag{7}
$$
其中 $\Theta_r=\operatorname{Tr}P^{rL}$。确实对首层方向平均后就是普通的扭转迹，而在 $g$ 上已经取特征标投影，故可固定首层方向为 $e$。

将 Haar 积分写为先在球面上取 $g e$，再右乘 $h\in H$。由 (6)，可只在 $e$ 附近写
$$
                  g e=\sqrt{1-|a|^2/L}\,e+a/\sqrt L,\qquad
                            a\in e^\perp ,
$$
以把 $e$ 送到该向量的平面转动为代表 $g=g_{a,L}$。球面密度为
$$
           \frac{L^{-d}}{|S^{N-1}|}\frac{da}{\sqrt{1-|a|^2/L}} .
$$
(6) 和 $\Theta_r=O_r(L^d)$ 使 $|a|$ 大的部分一致可忽略，先把方向限制到步长小于固定常数的球冠即可避开密度分母为零。对 $|a|$ 有界，(5) 允许先只保留有限多个 $S$。对这些 $S$，(3) 中压缩矩阵的迹绝对值至多 $d_S$。由[亲和度 (3)](affinity.md#结论)，在这些积分中可将 $I(g_{a,L}h,y_L)$ 换为
$$
            e^{-\rho|a|^2/(2r)-d B_r}\mathcal F_r(h,y_L/L).
$$
收敛在所取紧集上一致，因为任意收敛的 $a,h,y_L/L$ 列都给该极限。结合[普通热迹 (1)](affinity.md#结论)及 $|S^{N-1}|c_N=(2\pi)^d$，剩下的 $a$ 测度恰为协方差 $rI/\rho$ 的中心高斯概率，记作 $\gamma$。

因此对任意给定精度，可先取有限的 $S$ 集 $\mathcal T$，再取充分大 $L$，将 (7) 在该精度内写成
$$
    \sum_{S\in\mathcal T,\,S\prec R}
       \int_H \overline{\operatorname{tr}
              \left[\left(\int A_{R,S}(g_{a,L})\,d\gamma(a)\right)S(h)\right]}
                               \mathcal F_r(h,y_L/L)\,dh .
                                                                    \tag{8}
$$
球冠外的 $g_{a,L}$ 任取，只在高斯尾上影响读数。误差仍对 $R,y_L$ 一致。可先固定球冠坐标的截断半径支付 (6) 的尾，再按 (5) 选 $\mathcal T$。对极限表达式的高斯尾，无须乘 $\sum_{S\in\mathcal T}d_S$，因为在 $h$ 上积分后，每个压缩矩阵只读其归一化迹，各项绝对值之和至多 $\mathcal F_r(1,0)$。

## 增长的内部次数

取 $e=e_N$，$X_j$ 为把 $e$ 朝 $e_j$ 转动的生成元，$1\le j\le N-1$。置 $Y_j=dR(X_j)/\sqrt L$。由 $R$ 在 $n(R)$ 阶张量中出现，对 $n(R)\le D\sqrt L$ 有
$$
             \|Y_j\|\le D,\qquad \|[Y_i,Y_j]\|\le D/\sqrt L .
$$
因此一致地
$$
 \begin{aligned}
     \int R(g_{a,L})\,d\gamma(a)
       &=\int\exp\left(\sum_j a_jY_j\right)d\gamma(a)+o(1)\\
       &=\exp\left(\frac{r}{2\rho}\sum_j Y_j^2\right)+o(1) .
 \end{aligned}                                                       \tag{9}
$$
这里是算子范数。第一步用有界 $a$ 上的转角 $\arcsin(|a|/\sqrt L)$，再用酉性舍去尾。第二步对矩阵指数的级数先截到固定阶，余量可由 $e^{C_D|a|}$ 积分统一控制。逐阶作高斯 Wick 配对，把同一对指标的两个矩阵移到相邻位置，所需交换次数在该阶固定，代价趋零。各配对合计就是右侧指数的相应系数。再去截断即得。

在 $S\prec R$ 上，$\sum_j Y_j^2$ 的值为 $-(C_R-C_S)/L$，其中 $C_S$ 是稳定子的二次 Casimir 值；$H=O(1)$ 时取零。因此在所选有限的 $\mathcal T$ 内，(9) 给 (8) 中的压缩为 $e^{-r\alpha_{R,L}} I_S+o(1)$。积分后，(8) 的主项就是
$$
      e^{-r\alpha_{R,L}}\sum_{\mathbf a}
            e^{-r\Omega(\mathbf a)}e^{2\pi\mathrm i p(\mathbf a)\cdot y_L/L}
                                                m_R(\mathbf a)
$$
在 $\mathcal T$ 上的截断。恢复全部 $S$ 时，因 $R|_H$ 无重数，所去尾由 $\mathcal F_r(1,0)$ 的相应特征标级数之尾控制。取上述精度趋零，得到 (7) 与此主项相差 $o(1)$。取 $y_L=0$ 即得全部动量的和。取离散 Fourier 系数时，模型侧的 $p(\mathbf a)$ 先按模 $L$ 读取。所有非主代表的贡献都在 $\Omega(\mathbf a)\ge\pi L$ 内，仍由同一绝对收敛级数给出一致的 $o(1)$。得 (1)。

## 取出谱与重数

在 $n(R)\le D\sqrt L$ 内，$\alpha_{R,L}$ 一致有界。以 $x=\exp[-(LE-\alpha_{R,L})]$ 为坐标，在各个谱点放质量 $x$，模型侧在 $x=\exp[-\Omega(\mathbf a)]$ 处按重数放相同质量。测度支撑在共同的有界闭区间，总质量按 (1) 一致有界。对 $r=1,2,\ldots$ 用 (1) 并乘 $e^{r\alpha_{R,L}}$，得到两测度每一固定阶矩相差 $o(1)$，从零次矩开始。多项式逼近允许一致地对任一固定连续函数比较。对端点避开模型谱的有界能量窗口，在 $x$ 坐标上远离零，把指示函数除以 $x$，由连续上下界夹住，过渡带取在没有模型谱之处。由此两种计数之差一致趋零，整数性给出最终的相等。缩小振子能量的固定邻域即得 (2)。

最后，[次数谱序 (1)](degree.md#结论)和[任意荷的能量下界](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)给
$$
                 LE\ge L E_{n(R)}
                       \ge c_\beta\min(n(R)^2/L,L n(R)).
$$
所以每个固定 $LE$ 上界都包含在某个允许的次数范围内。按全部动量求和的同一计数结论也排除了在有界窗口中另有逃到无穷横动量的谱。本页没有对这些新振子能级逐个作温度微分，也没有在有序集边缘保持一致的误差。
