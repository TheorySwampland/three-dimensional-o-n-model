# 平衡荷表上的有向三角与局部角腿

**研究推导，待复核。** 给出[有荷可见协方差](../onset/charge.md#半图上的定向界)的三阶形式。与[有空轴的三角界](triangle.md)相比，只用一对复荷和可见读数。背景中可以有任意固定的平衡荷表。三角中的两个磁核在汇合点处方向相反，故在镜面上平均时读到一对同号磁腿。

## 一条带方向的第三阶界

有限球面图，$N\ge3$，$s_x=(\Re z_x,\Im z_x,V_x)$，取[两荷实锥](../../continuity/cone-source.md#两个独立荷源及定向作用)中的作用，暂不加平面磁场。可见坐标允许任意实场和单点非正二次势。允许先乘任意固定的平衡正负磁腿表，每枚为非负窗。记 $\nu$ 为归一后的线性泛函，假定分母非零。仅在可见坐标上作概率解释。以下另允许[可见仿射因子](affine.md#任意局部乘积)。

还可在真镜面的半图上先固定面可见坐标和面整数荷 $q$，取相应的[角系数](rotation.md#半图与端核)作 $\nu$。这时要求原来磁腿表的总荷等于 $\sum q_i$。本页新增的磁腿 $x,y,h$ 可落在真面。在这样的点上直接乘 $r_i e^{\pm\mathrm i\varphi_i}$，按插入以后的整份表提取原来的 $q$ 次系数。

$x,h$ 代表非负窗，$y$ 可以是任意有号实窗，允许同一点重复用。取可见窗 $F=\sum_j a_j\cdot V_j$，逐点 $|a_j|\le h_j$。记
$$
        A_{xy}=\nu(z_x\bar z_y),\qquad
        B_{xh;yy}=\nu(z_x z_h\bar z_y^2),\qquad
        D_{xy}=\operatorname{Cov}_\nu(F,z_x\bar z_y).
$$
则
$$
   \boxed{\qquad
        |D_{xy}|^2
             \le A_{xh}\big(A_{xy}A_{hy}-B_{xh;yy}/2\big),
          \qquad A_{xy}A_{hy}-B_{xh;yy}/2\ge0 .
       \qquad}                                                     \tag{1}
$$
对非负 $y$，有
$$
       |D_{xy}|^2\le A_{xy} A_{xh} A_{hy}.
$$
交换正、负磁腿给同一乘积和另一份可扣项。最后两项中的 $A_{xh}$ 与 $A_{hy}$ 不能未经论证把指标倒置。

### 纯虚的单号源

在原表上另加
$$
           \mathrm i b\bar z_y+
            \epsilon(z_h+\bar z_h/4+\mathrm i F)
                           +u z_x ,
                  \qquad b\in\mathbb R,\quad\epsilon>0.
$$
若 $\Re u>0$，新增两类源实部的四倍乘积不小于新增可见虚部的模方。单号纯虚源不影响这个条件。由[锥逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，对 $u$ 的对数导数在零点实部非负，只要分母非零。确实可以先在各点的两荷方向都补一枚趋于零的正强度，再在磁标签方向作源微分并特化。逼近多项式在右半平面无零点，其对数导数可在实正点用各根求和直接判定符号。

真面时按[面变量的半平面逼近](common.md#相邻-laurent-系数)提取系数。新增面腿也可作为源变量。具体地，面点取 $z_i=r_i w_i$，某个源在此处的两种系数为 $\alpha,\beta$，实部均非负。指数 $\exp(r_i(\alpha w_i+\beta/w_i))$ 用
$$
             (1+r_i\alpha w_i/m)^m(1+r_i\beta/(m w_i))^m
$$
逼近。当 $w_i$ 在右半平面时，两项均非零，因为开、闭右半平面数之积不可能为负实数。故清去面分母并按面上次数微分、特化的步骤仍适用。

记 $\nu_\epsilon$ 为新增前两项后归一化的泛函。$\epsilon=0$ 时新增的指数仅有单号腿，配平使相对分母为一，故对充分小的 $\epsilon$ 可以使用 $\Re\nu_\epsilon(z_x)\ge0$。逐次配平，得
$$
   \nu_\epsilon(z_x)=\mathrm i b A_{xy}
      +\epsilon\left[\frac14 A_{xh}-b D_{xy}
               +b^2\left(A_{xy}A_{hy}-\tfrac12 B_{xh;yy}\right)\right]
                 +O_b(\epsilon^2).
$$
对任意固定实 $b$ 取实部，再让 $\epsilon\downarrow0$。括号是非负二次式，给出 (1)。这也给出 $y$ 位置指标上的矩阵不等式。

## 一枚实际角边的费用

在真镜面模型取无源左半图，面内边强取一半。仍固定面记录 $(v,q)$，写 $m=\nu(F)$，对开侧或面上的两点 $x,y$ 写
$$
      m_{xy}=\nu(F z_x\bar z_y)/A_{xy},
$$
零权处任取。真面点对的 $m_{xy}$ 只是在 $q-\delta_x+\delta_y$ 处读到的 $m$。若有实际边 $xy$，则 $m_{xy}$ 恰为在原角展开中按该边正向角腿副本数偏置的可见读数。因为标出一份副本再删去，留下的就是 $z_x\bar z_y$ 乘该半图的边强除以二。这种说法也允许一端或两端位于开侧。

用无源的真面律 $dP=\psi_q^2d\lambda$，$d\lambda$ 含可见先验和整数表计数。由 (1)，
$$
     \boxed{\quad
       \int A_{xy}|m_{xy}-m|^2\,dP
             \le\int A_{xh}A_{hy}\,dP
             =\langle z_x z_{\theta y}\bar z_h\bar z_{\theta h}\rangle .
       \quad}                                                       \tag{2}
$$
若面图有零权系数，最后等号可改成小于等于。这里 $\theta$ 是真面反射，等号是半图 Parseval，右侧对第二份系数取复共轭。另一方面 $\int A_{xy}\,dP=\langle z_x\bar z_y\rangle$。面点对情形也可由[同总荷预测差](metric.md#单点处的配对与真首达)得到。

在三维最近邻零场球面取[偶周期点积磁化率端点](../../continuity/endpoint.md)和[指定周期极限态](../../continuity/sphere.md)。设 $x,y$ 位于主真面上或开侧距面有界格数，二点相距有界格数。取 $h$ 为与面相距至少 $cR$ 的定标非负体磁窗，受固定光滑窗控制。先取热力学上极限，再取[宽二荷纪录](../twoplane/regular.md#结论)。此时
$$
                 \int A_{xy}|m_{xy}-m|^2\,dP\lesssim b_R .          \tag{3}
$$
确实，(2) 的同号两点 $x,\theta y$ 可按[一步移标签](../continuation/velocity.md#指定步的删边)并到 $x$，只付固定倍数。用[近远两腿 (3)](../twoplane/regular.md#结论)，或直接用[二荷逐腿界](../twoplane/envelope.md#分离多点)对与 $x$ 隔开、也互相隔开的两枚磁腿求和，即得 (3)。这一步不需 W。

令 $L_e$ 为一枚真实有向角边的副本数，$n_e=\mathbb E[L_e\mid v,q]$，边满足上述位置限制。则
$$
  \int \frac{|\operatorname{Cov}(F,L_e\mid v,q)|^2}{n_e}\,dP
                     \lesssim b_R,\qquad
  \int |\operatorname{Cov}(F,L_e\mid v,q)|^2\,dP
                     \lesssim b_R\log(2+R).
                                                                    \tag{4}
$$
第一式在 $n_e=0$ 处填零。它是 (3) 乘半图有向边强，因为协方差就是 $n_e(m_{xy}-m)$。第二式截在 $n_e\le C\log(2+R)$，余下用 $2\|h\|_1n_e$ 控制协方差。$n_e$ 的指数尾由条件 Jensen 和原图上只放大一份有向边的有界指数得到，见[角边次数的指数矩](count.md#一份加权估计)。$\|h\|_1$ 至多是 $R$ 的固定幂而 $b_R$ 至少是其固定负幂。取截断常数充分大即可。

在[一处平方半径](affine.md#一处平方半径的微分)令辅助强度为零，计算所有平方半径为一时、开侧离面有界格数的一点 $x$ 的微分。用 $a_x$ 记其平方半径。则
$$
            \int |\partial_{a_x}m|^2\,dP
                            \lesssim b_R\log(2+R) .                \tag{5}
$$
这里 $m$ 是无源的可见磁预测。因 $x$ 离窗有正宏观距离，微分只读接到 $x$ 的各条边。角部分已由 (4) 处理。可见部分逐轴用[仿射乘积 (1)](affine.md#任意局部乘积)，当辅助强度 $t\downarrow0$ 时，该式的 $\nu(z_w)/t$ 及 $\nu(\bar z_w)/t$ 分别趋于此页的 $A_{wh}$ 及 $A_{hw}$，由总荷配平即知。乘积在 $P$ 下积分至多为 (2) 中取 $x=y=w$ 的同号四点，是 $O(b_R)$。这就给出 (5)。这份微分在无源初图计算，不包含沿长前缀累计的导数。
