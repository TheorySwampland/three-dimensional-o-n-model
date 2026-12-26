# 跨两组纵场的真实开路与一侧同号荷

**原格推导，待复核。** 以下先在有限铁磁 XY 图上，取两组非负纵场 $u,v$。允许支撑相交，此时场端仍分标签。令
$$
     u=\eta f,\qquad \eta=\sum_i u_i>0,\qquad
       Z_f=\sum_i f_i z_i,\qquad
       C_v(f^k)=\langle Z_f^k\rangle_v .
$$
记 $\mathscr N$ 为总场 $u+v$ 下单份[实色配对](../arm/distinct.md#有限图)中一头接 $u$、另一头接 $v$ 的开路数。不计方向。$T(u,v)=u^{\mathsf T}K_{u+v}v$ 为相对角曲率，$K_h$ 是横向核。

## 一侧撤场

任意正整数 $k$ 有
$$
     \boxed{\qquad
       \mathbb E_{u+v}(\mathscr N)_k\le \eta^k C_v(f^k),
       \qquad \mathbb E_{u+v}\mathscr N=T(u,v).
          \qquad}                                                  \tag{1}
$$
尤其当 $T(u,v)\ge k$，
$$
                         T(u,v)-k+1\le\eta\, C_v(f^k)^{1/k} .           \tag{2}
$$
右侧是**未加 $u$**时的物理矩。$k=1$ 给通常的横向核撤场比较。还可得 $\Pr(\mathscr N\ge k)\le \eta^k C_v(f^k)/k!$。

证明时对每条指定开路从其 $u$ 腿出发，替换为一枚正复腿，保留该处外权。另一端必接 $v$，内积仍为一。先抽出选定的有序 $k$ 条路，保留真实绝对时间和余振幅 $p$。边与场的副本按下降阶乘消去，允许两头同点。按照[实色路积分](../../large-charge/fieldpair.md#实场下的单腿抽取)逐路进行，显式因子除 $\eta^k$ 外与从 $k$ 枚 $f$ 正腿抽到 $v$ 相同。未抽的背景仅留下配分比
$$
               \frac{Z_p(u+v)}{Z_{\mathbf1}(u+v)}
                      \le\frac{Z_p(v)}{Z_{\mathbf1}(v)} .
$$
这是对 $u$ 插值并用 Ginibre 的逐点磁化比较；这里 $Z_p$ 中所有普通边与场都计入余振幅。上界后的背景中只有 $v$，全部 $k$ 枚正腿必须各自与 $v$ 的一个不同副本配对，故求和正给 (1) 首式。单次标记时换两端为横色腿，得到 (1) 末式。等价地在两端相对角的[实色展开](../../lee/screen.md#任意源的不等式)中每条指定类型的路贡献一个余弦。再用 $(n)_k\ge(n-k+1)_+^k$ 和 Jensen 即得 (2)。

## 只在一张薄层施加软场

采用[大荷投影](projection.md#结论)中 $R,T$ 的无界纪录，$N_0=\lfloor R/2\rfloor$，设
$$
        w=W_{\lfloor N_0/8\rfloor}\le\epsilon_0 a_s,\qquad
                           1\le s\le N_0/1000 .
$$
$u$ 落在边长至多 $C R$ 的一张或固定张相邻坐标格面上，$v$ 与该处距离大于 $N_0$。图可任意删弱，$v$ 可取全正硬端的极限。对 $1\le k\le C_0R^2$，由[分片同号比较 (7)](projection.md#把全部标签放在同一层)，
$$
     C_v(f^k)^{1/k}\le C w
          \min\{1,(R/(s\sqrt k))^\alpha\},
              \qquad 0<\alpha<D_2-2\Delta .                         \tag{3}
$$
当 $R/\sqrt k<1$ 时也只需在一格处截断，因为 $k\le C_0R^2$。于是取 $k=\lfloor T(u,v)/2\rfloor$，或在 $T(u,v)<4$ 时用一阶，得到
$$
     \boxed{\quad
      T(u,v)\le C\min\{\eta w,\,
              (R/s)^{2\alpha/(2+\alpha)}(\eta w)^{2/(2+\alpha)}\} .
          \quad}                                                   \tag{4}
$$
这里 $T(u,v)\le C_0 R^2$ 可由[相位能量](../../lee/phase/rayleigh.md)在 $u$ 所在格层区域给速度一，邻接区外给零得到。对固定张面和有界强度格边，即使 $u$ 支撑连续分布也只付 $O(R^2)$ 条边。

假定齐次磁化满足[在 $j=\lfloor R/T^{1/3}\rfloor$ 处的单侧输入](projection.md#结论)，按该文 (6) 可取 $s\asymp R/T^{1/3}$。因此
$$
 \boxed{\quad
       T(u,v)\ge c T
           \quad\Longrightarrow\quad
              \eta\,w\ge c_\alpha T^{1+\alpha/6} .
       \quad}                                                       \tag{5}
$$
直接的单臂比较在左边成立时只要求 $\eta w\gtrsim T$。若只在 $R T^{-1/2+\epsilon}\le j\le C R T^{-1/3}$ 有同样输入，则 $\alpha/6$ 换成 $\epsilon\alpha$。若 $u$ 是支撑于一张格面的总剂量，厚度增加为随 $R$ 发散的量时不能原样沿用面片数。

## 对中段直接贯穿的意义

在实际标准柱写两端为 $L,H$，取离两端距离均大于 $N_0$ 的上述 $u$。由[相位曲率与撤场](../charge/soft.md#尺度一致的屏蔽所需场强)，
$$
     0\le T-L^{\mathsf T}K_{L+H+u}H\le T(L,u).
$$
故消去固定比例的直接贯穿也至少需要 (5) 的剂量。另一方面，按[相邻双层替换 (5)](../../large-charge/casimir.md#环面上的双层切口和体积平均)的平板切口，原有方法所用的每点强度量级为 $\sqrt T/R$，对应总剂量 $R\sqrt T$。在 $w\asymp a_{R/T^{1/3}}$ 时，上式新下界与该总剂量之比仍趋零。事实上正规变化给其比值至多为
$$
       C_\delta R^{\Delta+\delta-1}
              T^{1/2+\alpha/6-(\Delta+\delta)/3},
$$
$\delta>0$ 充分小。由 $T\le C R$，若 $T$ 的指数为正，再代入 $R$，总幂严格负正是因为 $4\Delta+\alpha<3$，后者由 $\alpha<D_2-2\Delta$ 和 $2\Delta<D_2<3/2$ 给出。此处只比较两种剂量的大小，未把平板的面密度界当作单根自由柱的替换公式。
