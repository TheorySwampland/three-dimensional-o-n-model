# 正磁窗的逐点上界与任意稀疏支撑

**研究推导，待复核。** 三维最近邻 XY 在 $\beta_\chi$ 的全格零场自由态，假设[非零全格距磁极限](../normalization.md)。记 $a_R^2=\langle z_0\bar z_{R e_1}\rangle$，维数 $1/2<\Delta<3/4$，$2\Delta<D_2\le3/2$。给定 $2\Delta<d\le3$，$R\ge1$。取有限支撑非负权 $f$，假设
$$
         \sum_x f_x\le 1,\qquad
         f(Q_l(x))\le(l/R)^d\qquad
           (x\in\mathbb Z^3,\ 1\le l\le R).                         \tag{1}
$$
允许在右侧加固定常数，等价于先缩放 $f$。不要求任何下密度或规则形状。给任意
$$
             2<q<\frac{\min(d,D_2)}{\Delta},\qquad
             \nu=\frac1{q-1}\in(0,1) .
$$

## 结论

对 $t\ge0$，$h=t f/a_R$ 沿第一轴，写 $m_h(x)=\langle X_x\rangle_h$。一致地有
$$
      \boxed{\quad
            \sup_x m_h(x)\le C a_R\min(t,t^\nu).
      \quad}                                                        \tag{2}
$$
允许任意有限子图和逐边减弱。因而对更大的任意非负纵场 $h'\ge h$，横向核 $K_{h'}(x,y)=\langle Y_xY_y\rangle_{h'}$ 满足
$$
               K_{h'}(x,f)\le C a_R^2(1+t)^{\nu-1}.                 \tag{3}
$$
给定任意确定向量 $|v_x|\le1$，$F=a_R^{-1}\sum_x f_x v_x\cdot s_x$ 有
$$
 \boxed{\quad
      \log\langle e^{tF}\rangle\le C\min(t^2,|t|^{1+\nu}),\qquad
      \langle e^{c|F|^q}\rangle\le C,\qquad
      \|F\|_p\le C p^{1/q}\quad(p\ge2).
 \quad}                                                             \tag{4}
$$
特别在二维平面与三维体积的均匀窗上，(4) 的矩指数均可任取大于 $\Delta/D_2$ 的数。

## 单侧磁场的镜向移动

先在全格上给任意有限支撑非负场 $h$。若它仅支在某张坐标面或面对角面的一侧，$x,x'$ 是相应镜面的一对格点且 $x$ 与场同侧，则
$$
                           m_h(x)\ge m_h(x').                       \tag{5}
$$
只用保持格点的镜面。在对称自由有限图上作[同侧折叠](../pressure/reflection.md#反射时删去非对称场)，取 $U=(s+s')/2$、$V=\mathcal J(s-s')/2$，$\mathcal J$ 逆时针转直角，同侧点列在前。给定半径后 $U=b n,\ V=\epsilon c n$，$n$ 是均匀单位圆向量，$\epsilon$ 独立公平号。所有坐标单项式的平均非负。镜像边对给非负系数的 $U\cdot U,V\cdot V$，固定点取 $U=s,V=0$，自镜像边给半径的函数。场在每对给
$h_i(U_i^1+V_i^2)$，也有非负系数。故按坐标展开得 $\langle V_x^2\rangle_h\ge0$，上标二指分量。送全格即得 (5)。这里需要比较的是同侧磁化，允许两侧场不同。

写 $m_h(Q)$ 为 $Q$ 上的均匀平均。任取充分大的整数 $r\le R$。有
$$
         m_h(x)\le m_{h\mathbf1_{Q_r(x)}}(x)
                        + C (R/r)^3 m_h(Q_R(x)).                  \tag{6}
$$
平移令 $x=0$，用[正场次可加](../../lee/response.md#正场与分离源)将近场取出。将远场按最大绝对坐标及三坐标符号分成至多 $24$ 组。旋转反射后每组都可以写成只含 $y_1>r,\ y_2,y_3\ge0$ 的点。对这一组，从原点按顺序在三张面作反射，
$$
   x_1+x_2=b,\qquad x_1+x_3=b+c,\qquad 2x_1=b+c+l ,
$$
其中 $r/16\le b,c\le r/8$，$r/2\le l\le3r/4$，取整数。
依次到达 $(b,b,0),(b+c,b,c),(l,b,c)$。每步都从无场侧移到含场侧，故该组的原点磁化不超过末点的磁化。末点可补回全部组及近场。对 $\gtrsim r^3$ 个末点平均，再将各组相加，得到 (6)。

## 近场递推与远场的熵

由 Ginibre 增边，只需在全格处理 (2)。固定整数 $N$，令 $A_N\ge1$ 是 $R\le N$、$f$ 满足 (1)、$t>0$ 时
$$
                        \frac{\sup_x m_{tf/a_R}(x)}{a_R t^\nu}
$$
的上确界与一的最大值。小场估计 $m_h(x)\le C t a_R$ 由 Ward 和 $K_h\le K_0$ 得到，确实在 $|x-y|\le R$ 的各二进壳上，可用 $a_l^2/a_R^2\le C(R/l)^{2\Delta+\delta}$ 和 (1)，取 $2\Delta+\delta<d$。外侧用总质量。大场有 $m_h(x)\le1$，故 $A_N$ 有限。

取固定小 $\lambda>0$，在 (6) 用 $r=\lfloor\lambda R\rfloor$，先假定 $R$ 大到 $r$ 可用。近场权改写为
$$
      f'=(R/r)^d f\mathbf1_{Q_r(x)},\qquad
      h\mathbf1_{Q_r(x)}=t' f'/a_r,\qquad
                 t'=t(r/R)^d a_r/a_R.
$$
$f'$ 在 $r$ 满足同样的 (1)。故 (6) 中近场的贡献除以 $a_R t^\nu$ 不超过
$$
         A_N (r/R)^{d\nu}(a_r/a_R)^{1+\nu}
                \le C A_N \lambda^{d\nu-(\Delta+\delta)(1+\nu)} .
$$
由于 $d>\Delta q$，可以先取 $\delta$ 充分小，再固定 $\lambda$ 使该项至多 $A_N/2$。

只须再看 $t\ge1$。正场律相对于零场律的相对熵至多
$$
             \sum h_y m_h(y)\le A_N t^{1+\nu} .
$$
对 $Q_R(x)$ 用[任意正磁倾斜的熵下界 (2)](budget.md#外加正场的熵)，得到
$$
       \frac{m_h(Q_R(x))}{a_R}
                   \le C A_N^{1/q}t^{(1+\nu)/q}
                    = C A_N^{1/q}t^\nu .
$$
因此
$$
              A_N\le C_\lambda+A_N/2+C_\lambda A_N^{1/q},
$$
其中小 $R$ 用平凡界和小场估计。由于 $1/q<1$，有一致的 $A_N\le C$。得到 (2)。由 $m_h=K_h h$ 和正场横核的单调性即有 (3)。最后把 (2) 对同向实磁窗的增压积分，再按[实磁倾斜](budget.md#实磁倾斜)作逐项支配，即得 (4)。

这个论证在 $d>D_2$ 时先通过三维体窗的二荷增压，再把熵控制送回稀疏支撑，不要求在支撑本身的维度上积分二荷核的平方。
