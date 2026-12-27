# 带同号外臂的触面费用与一张镜面上的方差余量

**研究推导，待复核。** 这里先取任意有限实铁磁球面反射图，整数 $N\ge3$。左右半图 $D,\theta D$ 不重叠，跨边均为 $(i,\theta i)$，外场为零。取非负窗 $u$ 支在 $D$，$z=s^1+\mathrm i s^2$，$Y=s^3$。$m\ge0$ 为任意固定整数。记 $S$ 为两半间的割，定义
$$
  T_m(u)=\int_{\gamma\,\mathrm{过割}}
             \frac{\langle z_u^m\bar z_{\theta u}^m\rangle_{\mathbf1-T^\gamma}}
                  {m!}\,d\mu_{uu}(\gamma).
$$
$\gamma$ 的两端各按 $u$ 取权，过割指使用至少一条跨边。下面给出[迟返比较](passage.md#一条触面根闭迹与额外的臂)的一个充分条件。对 $m=1,2$ 尚未证明该条件。

## 半图的三个非负数

按[两角计数和可见坐标](../onset/charge.md#穿边表)定义跨边记录 $\xi$。每条跨边取两个非负整数 $k_e,l_e$ 和一个标准实高斯向量 $v_e\in\mathbb R^{N-2}$，在左端的因子为
$$
    e^{\sqrt{J_e}v_e\cdot V_i-J_e|V_i|^2/2}
       \frac{(J_e/2)^{(k_e+l_e)/2}z_i^{k_e}\bar z_i^{l_e}}
          {\sqrt{k_e!\,l_e!}},\qquad V=(s^3,\ldots,s^N).
$$
右边取镜像共轭。写 $\psi$ 为左侧积分，另乘 $z_u^m$，除全图配分的平方根。参考测度为 $d\lambda$，整数计数、高斯取概率；$dM=\psi^2d\lambda$，总质量为 $\langle z_u^m\bar z_{\theta u}^m\rangle$。故只需 $\sum(l_e-k_e)=m$ 的扇区。$\psi\ge0$，用 $\nu$ 表左侧插入后按 $\psi$ 归一的泛函，限制到可见坐标为概率。可先设左侧连通且 $u$ 非零，零质量扇区直接略过。

置
$$
    A=\nu(z_u\bar z_u),\qquad
    L=\text{新增的两枚腿只在开半图中彼此相接的质量},
         \qquad M_Y=\nu(Y_u).
$$
$L$ 使用 $A$ 的分母和两倍单轴的普通桥质量。定义
$$
       R=\frac A{m+1}-L,\qquad
       D_0=\frac A{m+1}-2\operatorname{Var}_\nu Y_u .
$$
则逐份记录有
$$
             \boxed{\quad L\ge0,\qquad R\ge0,\qquad D_0\ge0 .\quad}  \tag{1}
$$
第一式由半图内配对。第二式把 $A$ 中新增的一枚负腿接到任一枚正 $u$ 腿，$m+1$ 种选择互不相交且同值。给定可见坐标时平面角计数非负，这个分拆也可在角配对上作，见[半图内直接接合](../onset/charge.md#穿边表)。可见块的实场及单点非正二次势不接上开半图内的标记路。

第三式要在[有荷协方差](../onset/charge.md#半图上的定向界)之前约去一个多重零点。先不插 $z_u^m$，保留记录，写 $U(t)$ 为左边另乘
$$
           \exp\{-\mathrm i t(z_u+\bar z_u)+2tY_u\}
$$
的积分，仍除同一配分平方根。由[实锥及两荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)，约去固定相位后 $U$ 是实根多项式的紧一致极限。确实新源方向在闭锥上，所有整数荷均为闭锥方向导数，场和惩罚在其余可见方向。总荷配平要求正 $u$ 腿比负 $u$ 腿多 $m$，故 $t=0$ 有恰 $m$ 重零点。写
$$
       \frac{m!\,U(t)}{(-\mathrm i t)^m\psi}
            =1+2t M_Y
                  +t^2\left(2\nu(Y_u^2)-\frac{A}{m+1}\right)
                      +O(t^3).
$$
商仍是实根多项式的极限，可对逼近式先除掉收敛到零的 $m$ 个根因子。取对数在原点的二次系数非正，即得第三式。直接先把这 $m$ 枚 $u$ 腿也微分出来会丢失 $1/(m+1)$。

## 两份积分的精确单位

有
$$
   \boxed{\begin{aligned}
      \int R\,dM &= m!\,T_m(u),\\
      \int D_0\,dM &= 2\int M_Y^2\,dM
              =\frac{\langle z_u^{m+1}\bar z_{\theta u}^{m+1}\rangle}{m+1}.
   \end{aligned}}                                                    \tag{2}
$$
在 $A$ 的全图配对中，所有负腿只可接正 $u$ 腿，新增负腿可任选其中之一。选定以后余下的两侧标签有 $m!$ 种编号搭配。$L$ 在全图中正好去掉新增这条 $u\to u$ 路没用过跨边的部分，其他路和闭迹仍可任意跨割。跨边的高斯和角计数在接回时同时恢复所有剩余半径。因此得首行。把这一对新增腿换成两枚 $\sqrt2\,Y_u$，只能彼此相配，恰是同一全图质量。故
$\int A/(m+1)\,dM=2\int\nu(Y_u^2)dM$。在两侧各添一枚 $\sqrt2Y$ 计算 $2\int M_Y^2dM$，这次只能在两侧互配；把它们换回平面腿则有 $m+1$ 个等价伙伴。得到第二行。上述论证只在全图使用颜色旋转和指定配对，未把 $\nu$ 在所有颜色上当作正概率。

## 一项充分条件

若对某个 $m$ 有
$$
                     \int R\,dM\le C_m\int D_0\,dM,                 \tag{3}
$$
则 $T_m(u)\le C_m\langle z_u^{m+1}\bar z_{\theta u}^{m+1}\rangle/(m+1)!$。当然逐份记录的 $R\le C_m D_0$ 更强。这里无需主张
$2\operatorname{Var}_\nu Y_u\le L$，后者相当于逐份取常数一。特别不能对带荷图直接援引无荷的实场标记路比较，见[固定角表的两路例](../schur/diamond.md)。该反例检验的是互异两处可见协方差，并未给出 (3) 的否定。

说明如何使用任意非负 $u$ 的版本。在[反读首达路](passage.md)的三维周期极限设置中，令 $d(i,S)\asymp R$，真实终窗 $F$ 全部在该面上方且与面分开正比例距离。取平面正下方半格的反射割及其周期对面。$i\to i$ 闭迹若访问原面则必过割。取
$$
                         u=\delta_i+\sqrt{g_R}\,\theta F .
$$
两个加项都在同一开半图。$G(u,\theta u)\lesssim g_R$，故 (3) 及[同号上界](../frame/orient.md#同号端撤场)将给
$$
           g_R^{m/2} W_m(i,S)\le T_m(u)\lesssim_m g_R^{m+1}.        \tag{4}
$$
特别 $m=1,2$ 将把[两项真迟返](passage.md#先保留首越限制)的上界改为 $C g_R^{3/2}, C g_R^2$。这里只需要对所选 $u$ 的 (3)，不涉及在已给定的整数表上换窗。
