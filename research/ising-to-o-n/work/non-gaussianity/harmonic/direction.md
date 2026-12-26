# 任意底图上再加一根共同方向

**研究推导，待复核。** 将[实场与平方长度的仿射参数](affine.md#使实场的位移成为仿射变量)用于[同时热流](simultaneous.md)中的高斯槽。这里允许任意多份先前已存在的方向。逆阵更新只把**新加的一份**计入成本。

## 秩一源项

取 $N\ge3$，$c_i>0$，$B=W W^\top$ 有逐项非负的实因子 $W$，秩不限。给一列 $v\ge0$，$t>0$，令
$$
     A=B+t v v^\top,\qquad Y_i=h_i+v_i y,\qquad
                         h_i\in E,\quad y\in\mathbb R^N,\quad
                         \dim E\le N-2 .
$$
记 $\partial_\nu$ 为 $y_\nu$ 的导数。用[热流的系数括号](simultaneous.md#当前方差和当前位移)，即
$$
 \Gamma=Z(I-AZ)^{-1},\quad
 \langle Q\rangle=
   \frac1{P_0}\left[\prod_i Z_{ii}\right]
      \det(I-A Z)^{-N/2}
      e^{\sum_i c_i Z_{ii}+\operatorname{tr}(Y^\top\Gamma Y)/2}\,Q,
             \qquad R=\langle\Gamma\rangle .
$$
$P_0$ 使 $\langle1\rangle=1$。则
$$
 \boxed{\qquad
       R v v^\top R-\langle\Gamma v v^\top\Gamma\rangle
          \succeq\frac{t}{1+t v^\top R v}
                   \sum_{\nu=1}^N(\partial_\nu R)v v^\top
                                               (\partial_\nu R) .
         \qquad}                                                    \tag{1}
$$
这推广了[无底图的源项 (3)](parabola.md#任意位移的源项)。若 $E=\{0\}$，位移正是沿新增方向的共同平移。若 $E\ne\{0\}$，允许非共线位移，$y$ 仍有全部 $N$ 个自由度。取 $(\sqrt t\,v,y/\sqrt t)$ 代替 $(v,y)$ 即可将 $t$ 归一为一，以下先用此单位。

## 底图上的多项式

写 $\Gamma_B=Z(I-BZ)^{-1}$。以实列 $p$ 定义
$$
 F(p)=\left[\prod_i Z_{ii}\right]
       \det(I-BZ)^{-N/2}
          \exp\left(\sum_i c_i Z_{ii}
                   +\tfrac12\operatorname{tr}(h^\top\Gamma_B h)
                   +p^\top\Gamma_B v\right) .
$$
这是实稳定多项式。确实以 $e_\pm=(e_1\pm\mathrm i e_2)/\sqrt2$ 表示 $E^\perp$ 中两轴构成的复向量，$e_\pm^2=0,\ e_+\cdot e_-=1$。将第 $i$ 行位移取成
$$
                 h_i-\mathrm i p_i e_+ +\mathrm i v_i e_-
$$
后，每个因子为 $c_i$ 加位移后实高斯列的双线性平方一半。按[波算子闭包](../../continuity/cone-heat.md#陈述)对 $W$ 的每根非负列取共同高斯平均，保持两平面荷变量的稳定性，正如[平面荷源](../../continuity/cone-source.md#平面荷的逼近系数)。其中 $\mathrm i v_i$ 可先加小正实部再取限。高斯配方给出所列的 $F$。

对 $x\in\mathbb R^N,\ s\ge|x|^2/2$，置
$$
                 r=s-|x|^2/2,\qquad p=s v+h x .
$$
有
$$
             F(sv+h x)>0,\qquad
                     -\nabla_p^2\log F(p)\succeq0 .                 \tag{2}
$$
确实此时指数里的位移项可写成
$$
       \tfrac12\operatorname{tr}[(h+vx^\top)^\top
                        \Gamma_B(h+vx^\top)] + r v^\top\Gamma_B v .
$$
第一项是真位移。第二项作幂展开，各系数以及对任意非负列作 $p$ 微分的各系数都是非负的。因 $\Gamma_B$ 的每步非负，未用槽上是真位移配分。故平移后的 $F(p+\cdot)$ 是有正的常数项的非负系数实稳定式。按[实稳定式的齐次化](affine.md#使实场的位移成为仿射变量)即得 (2)。

## 抛物面的流量项

对任意实列 $f$ 令
$$
         m=\partial_f\log F,\qquad D=-\partial_f^2\log F.
$$
在 $r>0$ 的抛物面上取概率
$$
       d\nu=e^{-V}\,ds\,dx=
          P_1^{-1}(2\pi)^{-N/2}
             e^{-s+x\cdot y-|y|^2/2} F(sv+h x)\,ds\,dx ,
$$
边界 $r=0$ 上取 $d\mu=e^{-V}\,dx$，记 $a=\mu(1)$、$b=\mu(x)/a$。由 (2) 和 $p$ 的仿射性，
$$
               |\nabla m\cdot l|^2\le D\,V''[l,l],
                      \qquad V''\succeq0 .
$$
所以[抛物面边界方差式 (1)](parabola.md#一个带边界值的加权方差式)逐字给
$$
       \mathbb E_\nu\,r(m^2-D)
              +|\mathbb E_\nu[(x-b)m]|^2
                                 \le(\mathbb E_\nu m)^2/a .        \tag{3}
$$
该证明中唯一使用单槽因子结构的是
$2\nabla m\cdot l\le D+V''[l,l]$，现在由上式给出。线性项 $x\cdot y$ 也不改 Hessian。穷竭时 $F$ 由高斯积分和非负步展开至少为 $\prod c_i$，所有所用偏导至多多项式增长。

对照高斯积分。令 $\rho=v^\top\Gamma_B v$，则
$$
  \Gamma v=\frac{\Gamma_B v}{1-\rho},\qquad
           1+v^\top\Gamma v=\frac1{1-\rho}.
$$
先在 $r=0$ 积分，此时 $x$ 为均值 $y$ 的标准高斯，形成 $A=B+vv^\top$ 与给定 $Y$，故 $a=P_0/P_1$。再加入 $r$ 积分，指数因子 $e^{r\rho}$ 与 $e^{-r}$ 合并给 $1/(1-\rho)$，若乘 $r$ 再积分则给 $1/(1-\rho)^2$。于是
$$
 \begin{aligned}
    1+v^\top R v&=1/a,
       & f^\top Rv &=a^{-1}\mathbb E_\nu m ,\\
    \langle(f^\top\Gamma v)^2\rangle
        &=a^{-1}\mathbb E_\nu\,r(m^2-D),
       & \nabla_y(f^\top Rv)&=a^{-1}\mathbb E_\nu[(x-b)m].
 \end{aligned}
$$
最后一式是将位移放到高斯密度上求导，分母同样微分。将 (3) 除以 $a$ 就得 (1)。

## 保留旧步的比较

恢复 $t$，令 $K=\langle\Gamma_B\rangle$，即不改真空，仅禁止开路上的全部新增步。则
$$
        \boxed{\qquad
          K\succeq R-\frac{t R v v^\top R}{1+t v^\top Rv} .
                \qquad}                                           \tag{4}
$$
由[逆阵热流 (3)](simultaneous.md#一个充分条件)用速度 $vv^\top$ 及更新量 $tvv^\top$，右侧减自 $K$ 的差在带漂移热算子下为 (1) 的两侧之差按 $(I+t vv^\top R)^{-1}$ 作合同。这里 $K$ 的分子与分母都解相同的共同平移热方程，因为 $\Gamma_B$ 不随 $t$ 变。初值的差为零。$R$ 逐项非负，故分母至少一，全部所需函数至多多项式增长。将差乘回配分再作热核积分即得 (4)。

多份方向同时付费时，(1) 右边的 $t vv^\top/(1+t v^\top Rv)$ 仍待换成[总热流](simultaneous.md#一个充分条件)中的完整更新矩阵。仅对新增方向有 (4)，并不给此前已经删除某些旧步后的 (4)。
