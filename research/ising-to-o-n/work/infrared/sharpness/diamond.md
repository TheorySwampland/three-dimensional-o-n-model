# 四维投影平均的一个负导数

考虑[四维投影平均](../four-radius.md#在扩大后的半柱上作一次角平均)中的 $w_L(t)$。这里 $W_H$ 的角配分只到左半柱 $H$，而取四维平均的无源图是严格扩大的 $H'$。对一切充分大的固定 $\beta$，即使保留该文的柱、端场和带场，$w_L$ 也不一定逐点非减。反例位于某些四维半径极小的参数区，本文不从它推断真实半径分布上平均导数的符号，也不处理 $H=H'$。

## 一个四点协方差

取无场 $O(4)$ 图，四点 $a,u,b,v$ 依次排成环，四边耦合均为 $\beta$，自旋长度一。给定正交二维平面 $P$ 和 $Q$，记录所有 $P$ 投影长度，记为 $\mathcal R$。定义
$$
          S_{ij}=\mathbb E[s_i\cdot s_j\mid\mathcal R].
$$
两条对角线有
$$
    \boxed{\qquad
        \operatorname{Cov}(S_{ab},S_{uv})
                 =-\frac{\log\beta}{8\beta^3}+O(\beta^{-3})
                         \quad(\beta\to\infty).
    \qquad}                                                        \tag{1}
$$
被测的是两个条件均值的协方差，因而 (1) 不给出两个原始点积的负协方差。

### 角积分

写两平面长度 $c_i=\cos\theta_i,\ s_i'=\sin\theta_i$，$0\le\theta_i\le\pi/2$。下文用 $s'_i$ 表示长度以区别于整根自旋。先验密度为 $2c_i s_i'$，两角独立均匀。给定 $\theta$ 后两平面独立，各为圆周模型。记 $Z(r)$ 为长度表 $r_i$ 的圆周配分，$g_{ij}(r)$ 为其两点角差的余弦均值。故
$$
  S_{ij}=c_i c_j g_{ij}(c)+s'_i s'_j g_{ij}(s'),\qquad
  d\mathbb P(\theta)\ \propto\
             \prod_i(2c_i s'_i)\, Z(c)Z(s')\,d\theta .
$$

令 $h=\beta^{-1/2}$。若 $r_i=r l_i$，$1/2\le l_i\le3/2$，$\kappa=r/h\ge1$，则一致有
$$
 \begin{split}
 Z(r l)&=
    e^{\kappa^2\sum_{\{i,j\}}l_i l_j}
      (2\pi)^{-3/2}\kappa^{-3}\tau(l)^{-1/2}
                (1+\kappa^{-2} B(l)+O(\kappa^{-4})),\\
 1-g_{ab}(r l)&=
            \tfrac12\kappa^{-2} R_{ab}(l)
                  +\kappa^{-4}C_{ab}(l)+O(\kappa^{-6}),\\
 \tau(l)&=l_a l_b l_u l_v(l_a+l_b)(l_u+l_v),\\
 R_{ab}(l)&=\frac{1/l_a+1/l_b}{l_u+l_v}.
 \end{split}                                                       \tag{2}
$$
换另一条对角线也成立。$B,C_{ab},C_{uv}$ 是光滑有界函数，且 $C_{ab}(\mathbf1)=C_{uv}(\mathbf1)$。

为核对余项，固定一个角为零，其余三个取 $[-\pi,\pi]$ 中的代表。减去最大值后取反的能量
$\sum l_i l_j(1-\cos(\varphi_i-\varphi_j))$
在整盒都不小于 $c_*|\varphi|^2$，由局部正定及盒中唯一零点可知，常数对上述 $l$ 一致。换元 $z=\kappa\varphi$，主指数为负的图 Laplace 二次型的一半。四次修正为
$\kappa^{-2}\sum l_i l_j(z_i-z_j)^4/24$。在 $|z|\le\kappa^{1/8}$ 上将指数展开至这项，误差由 $\kappa^{-4}$ 乘固定多项式和高斯尾控制，外部小于任意固定逆幂。对 $1-\cos(\varphi_a-\varphi_b)$ 同时展开至四次，误差再多得 $\kappa^{-2}$。相除得到 (2)，修正系数是光滑高斯矩。三阶主子式 $\tau$ 可直接展开，或枚举四棵生成树。高斯中 $z_a-z_b$ 的方差是电导 $l_i l_j$ 下的两点电阻，两条长度二的支路并联即得 $R_{ab}$。

### 三个差模

令
$$
 \begin{array}{ll}
 \theta_a=\theta+h(d+x)/2,&\theta_b=\theta+h(d-x)/2,\\
 \theta_u=\theta+h(-d+y)/2,&\theta_v=\theta+h(-d-y)/2 .
 \end{array}
$$
Jacobian 的绝对值为 $h^3$。写 $c=\cos\theta,\ s=\sin\theta$，
$m=\min(c,s)$，$R=|d|+|x|+|y|$。在
$$
                      m>A h(1+R)                                    \tag{3}
$$
内取固定充分大的 $A$。两个平面的长度表都能使用 (2)。记
$$
          L(\theta)=\frac{\cot\theta-\tan\theta}{2},\qquad
          U(\theta)=\frac{\cot^2\theta+\tan^2\theta}{4},
          \qquad V(\theta)=C_{ab}(\mathbf1)(c^{-2}+s^{-2}).
$$
令 $D_{ij}=h^{-2}(1-S_{ij})-3/2$。则
$$
 \begin{split}
 D_{ab}&=\tfrac12(x^2-1)+hL(\theta)d
                         +h^2(U(\theta)d^2+V(\theta))+E_1,\\
 D_{uv}&=\tfrac12(y^2-1)-hL(\theta)d
                         +h^2(U(\theta)d^2+V(\theta))+E_2,\\
 |E_1|+|E_2|&\le C(1+R)^k\big(h^2+(h/m)^3\big)
 \end{split}                                                        \tag{4}
$$
对某固定整数 $k$ 成立。确实，两个长度乘积的和为 $\cos(hx)$。角损失的主电阻项在 $P$ 平面给
$$
 \frac{c_a+c_b}{c_u+c_v}
  =\frac{\cos(\theta+hd/2)}{\cos(\theta-hd/2)}
       \frac{\cos(hx/2)}{\cos(hy/2)}
  =1-hd\tan\theta+\frac{h^2d^2}2\tan^2\theta
              +O\big((1+R)^k(h^2+(h/m)^3)\big).
$$
在 $Q$ 平面将 $-\tan\theta$ 换为 $\cot\theta$。用 $uv$ 对角线时两个比值各自倒置。最后 (2) 中的四次修正取等长表的值，替换的误差至多 $C(h/m)^3(1+R)^k$。这里保留了所有可能在积分后带一个对数的二阶项。

### 密度与端区

去掉常因子 $(2\pi)^{-3}h^9 e^{4/h^2}$ 后，记未归一密度为 $p_h(\theta,d,x,y)$。在 (3) 内有
$$
 \begin{split}
 p_h={}&4cs\,e^{-2d^2-(x^2+y^2)/2}
       \big[1+h^2(b_0+b_d d^2+b_x x^2+b_y y^2)\big]+E_3,\\
 |b_0|+|b_d|+|b_x|+|b_y|&\le C/m^2,\\
 |E_3|&\le C cs (1+R)^k e^{-c_* R^2}
                           \big(h^2+(h/m)^3\big),
 \end{split}                                                        \tag{5}
$$
其中 $b$ 只依赖 $\theta$，正数 $c_*$ 可逐次减小。为此，两份圆周配分的首指数相加为
$4\cos(hd)\cos(hx/2)\cos(hy/2)/h^2$。改成二次近似的密度误差由 $h^2$ 乘固定多项式和高斯尾控制。主振幅为
$$
    \frac{16\prod_i\sqrt{c_i s'_i}}
          {\sqrt{(c_a+c_b)(c_u+c_v)(s'_a+s'_b)(s'_u+s'_v)}} .
$$
等长时为 $4cs$。关于四点的梯度在等长表上各分量相等，故差模无一次项。对换 $a,b$ 或 $u,v$ 各自保持振幅，故二次项不含混合项。按 (3)，振幅除以 $4cs$ 后到三阶的每个 $l$ 阶导数都是 $O(m^{-l})$。两份 $B$ 修正的主项也只依赖 $\theta$，由此得 (5)。

(3) 的补集对 $1,D_{ab},D_{uv},D_{ab}D_{uv}$ 四个量的未归一积分均为 $O(h^2)$。给出具体估计。全域首先有
$$
 e^{-4/h^2}Z(c) Z(s')\le e^{-c_* R^2},
$$
因为 $1-\cos(\theta_i-\theta_j)$ 在角度区间内下界为角差平方的正常数倍。若 $h(1+R)>1/(8A)$，这个界可吸收 $h^{-6}$ 和 $D_{ij}=O(h^{-2})$ 的所有损失。否则在 (3) 外，一组长度表全部为 $O_A(h(1+R))$，另一组全部为 $1-O_A(h^2(1+R)^2)$。对大长度表用 (2) 得额外 $O(h^3)$ 因子，且该表余弦均值至少为 $1-C h^2$。小长度表余弦均值非负。因此 $|D_{ij}|\le C_A(1+R)^2$。单点先验因子之积至多为 $C_A h^4(1+R)^4$，合并得 $p_h\le C_A h(1+R)^4 e^{-c_*R^2}$。可用的 $\theta$ 区间总长至多 $C_A h(1+R)$，证毕。

### 协方差

在 (4)、(5) 所得积分中可将 (3) 换成 $m>Ah$ 并对三个差模作整个实空间的高斯积分，误差 $O(h^2)$。事实上新增区域有 $m\le Ah(1+R)$，同时 $h/m$ 有界，将 $cs$ 在对应角区积分至多为 $C h^2(1+R)^2$。余项的可积性还用到
$$
             \int_{m>Ah} cs\big(h^2+(h/m)^3\big)\,d\theta=O(h^2).
$$
在主高斯律下 $d,x,y$ 独立，方差依次为 $1/4,1,1$。两个中心化二次项 $\tfrac12(x^2-1),\tfrac12(y^2-1)$ 的乘积，即使再乘 (5) 中任意一个二次单项，其均值仍是零。每个中心化二次项与 (4) 中另一个方向保留的二阶项的乘积也有零均值。因而唯一会给出对数的乘积为 $-h^2 L(\theta)^2 d^2$。归一化后
$$
 \begin{split}
 \mathbb E D_{ab}D_{uv}
   &=-\frac{h^2}4
        \frac{\int_{m>Ah} 4cs L(\theta)^2\,d\theta}
             {\int_0^{\pi/2}4cs\,d\theta}
       +O(h^2)
     =-\frac{h^2}4\log(1/h)+O(h^2).
 \end{split}
$$
分子角积分为 $2\log(1/h)+O(1)$。密度归一化的相对误差与两个 $D$ 的均值都是 $O(h^2\log(1/h))$，不影响上式的误差阶。乘 $h^4$ 即为 (1)。

## 放回自由柱

令 $d$ 为原切面层，记 $I$ 为近带，$\{2,\ldots,d-2\}$ 包含 $I$，且 $H'$ 至少比 $H$ 多一层。取横截面内的一个单位方格，四角顺序仍为 $a,u,b,v$，加层号作下标。在以下点取四维半径一。

* 第 $d-1$ 层的单位方格。
* $a$ 角向左至第 $1$ 层的竖线，$b$ 角也向左至第 $1$ 层。
* $u,v$ 角各向右至第 $d+1$ 层的竖线。

在 $a_0$ 取半径 $\delta>0$。最后在 $j=b_{d+1}$ 将平方半径 $t_j$ 从零向上变化。其余点半径皆为零。这里 $a,b$ 互为对角，$u,v$ 互为对角，没有平行竖线之间的额外边。第 $d$ 层内半边的约定不影响这张图。$j$ 的两个非零邻点恰为 $u_{d+1},v_{d+1}$。

先取 $t_j=0$。记 $k=\mathbb E_\beta(s_1\cdot s_2)>0$ 为四维单位自旋的单边均值。积分掉 $j$ 时插入的权重为
$$
  1+\frac{\beta^2 t_j}8 |s_{u_{d+1}}+s_{v_{d+1}}|^2+O(t_j^2).
$$
$W_H$ 本身不读 $j$。沿两条右侧树枝取条件期望，每条走两步，故
$$
   \left.\partial_{t_j}w_L\right|_{0+}
         =\frac{\beta^2 k^4}{4}
               \operatorname{Cov}(W_H,s_{u_{d-1}}\cdot s_{v_{d-1}}).       \tag{6}
$$
右侧概率为未接 $j$ 的四维无源图，仍含两条左侧竖线。

把 $P$ 平面写成复数，令
$F_{ik}=\mathbb E[z_i\bar z_k\mid\mathcal R]$
为给定半径后的圆周二点，已含实际长度。记 $\lambda=\xi/2>0$，可以是任意大的固定数。左端唯一非零半径是 $a_0$。在 $H$ 中它也只有一个非零邻点 $a_1$。将负荷源按次数展开，角总荷守恒给
$$
       W_H=1+\lambda\frac{\beta}2 r_{a_0}(P)^2
                    \sum_{i\in I} F_{a_1 i}+O_{\lambda,\beta,H}(\delta^4).
                                                                         \tag{7}
$$
这里 $i\in I$ 指带内点，$F$ 可删去 $a_0$ 计算。确实，负荷一次时该叶边传角一次，因子为
$B(\beta r_{a_0}(P)r_{a_1}(P))$，其中 $B(s)=I_1(s)/I_0(s)=s/2+O(s^3)$。负荷 $l\ge2$ 次时除源自身的 $\delta^l$ 外，叶边还要传 $l$ 次，$I_l(s)/I_0(s)\le(s/2)^l/l!$，故余项一致成立。该不等式也可直接比较两边级数。

令 $\delta\downarrow0$，叶点单位方向趋于独立均匀，$r_{a_0}(P)^2/\delta^2$ 的均值趋于 $1/2$。当 $i$ 在同一条 $a$ 竖线时，$F_{a_1i}$ 只用这条树枝的半径。给定接点自旋后，菱形的 $u,v$ 点积均值由整体旋转不依赖该接点方向，故这部分协方差为零。当 $i=b_l$，给定菱形自旋，积分掉两侧的左竖线得
$$
       \mathbb E[F_{a_1 b_l}\mid\text{菱形自旋}]
          = k^{d-2+d-1-l} F_{a_{d-1} b_{d-1}} .
$$
每步只用了树边的条件平均
$\mathbb E[r_{\mathrm{child}} B(\beta r_{\mathrm{child}} r_{\mathrm{parent}})
                       \mid s_{\mathrm{parent}}]=k r_{\mathrm{parent}}$，
亦见[树枝的角读数](tree-score.md#桥上的条件平均)。菱形上的 $F_{ab}$ 在交换两个平面后与原量之和正是 $S_{ab}$，而 $u,v$ 的点积不变。因此
$$
  \lim_{\delta\downarrow0}\frac{\partial_{t_j}w_L|_{0+}}{\delta^2}
     =\frac{\lambda\beta^3 k^4}{32}
             \left(\sum_{l\in I} k^{d-2+d-1-l}\right)
                        \operatorname{Cov}(S_{ab},S_{uv}).              \tag{8}
$$
由 (1) 对固定充分大的 $\beta$ 严格为负。先固定图及任意正的 $\xi$，再取足够小的 $\delta$，得到负向变化。所有角配分在紧半径盒上连续，且分母严格正。因此还可将比较用的两个半径表都移到开盒内部，保持严格不等式。这里没有证明临界 $\beta$ 本身也会出现反例。
