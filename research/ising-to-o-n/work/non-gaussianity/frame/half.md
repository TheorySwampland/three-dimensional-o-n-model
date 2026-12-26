# 整核饱和要求一份严格超过 Wick 值的三点

**研究推导，待复核。** 在[小盒稀疏的后果](saturation.md#只用宽纪录的必要条件)中，若没有可积纪录，仍能用真镜面约束饱和。三维零场最近邻球面、固定有限 $N\ge3$，先取偶周期磁化率端点的原温度周期热力学极限。设 W，沿 $3/2<\rho<2$ 宽二荷纪录取[任意混色磁链](../duplicate/mixed.md#混色的分离极限)的共同子列。不需要另给外端。以下没有为真空三点证明所需的上界。

## 陈述

用 $\mathbf X=\sqrt2s$。取三个复零方向 $a,b,c$，两两双线性内积均为一，例如
$$
     a=(1,\mathrm i,0)/\sqrt2,\quad b=(1,-\mathrm i,0)/\sqrt2,\quad
                          c=(\sqrt2,0,\mathrm i\sqrt2).
$$
记 $D_a(x)$ 为把 $(a\cdot\mathbf X)^2$ 除以 $b_R$ 的格点单点读数，$x$ 为定标位置，其余同理。置
$$
       H(x,y,z)=\lim\langle D_a(x)D_b(y)D_c(z)\rangle
$$
于三点互异处。则
$$
 \boxed{\quad K=4\alpha^2G^2\quad\Longrightarrow\quad
       \sup_{x,y,z}
        \frac{H(x,y,z)}{8\alpha^3G(x-y)G(y-z)G(z-x)}>1 .\quad}       \tag{1}
$$
分母是把每枚张量换成同一磁场的 $\alpha$ 倍 Wick 平方的三点值。仅按[含磁腿的连通式](../tensor/apply.md#结论)还不能作这个替换。尤其在不可积情形，不能将余项直接取作独立随机分布来套用[可积时的指数矩](../blocktilt/cap.md)。

## 根闭迹触面

反设饱和且 $H$ 处处不超过上式的分母。取根 $w$ 与真坐标面距离 $d>0$，另一侧开半空间为 $U$。以 $\mu_{ww}$ 表格点根闭迹的普通桥测度，总质量 $2/N$。用实际时间 $T$，对非负光滑紧支于 $U$ 的 $v$ 记 $L(v)=\sum_i v(i/R)T_i/(R^3 b_R)$。则
$$
 \begin{aligned}
  \limsup b_R^{-1}\mu_{ww}\{L(v)>0\}&\le\alpha G(2d),\\
  \lim b_R^{-1}\int L(v)\,d\mu_{ww}
        &=2\alpha^2\int G(w-y)^2 v(y)\,dy,\\
  \lim b_R^{-1}\int L(v)^2\,d\mu_{ww}
        &=\tfrac14\iint v(y)H(w,y,z)v(z)\,dy\,dz .
 \end{aligned}                                                      \tag{2}
$$
第一项用[真平面根闭迹 (1)](../positive/gain.md#结论)，先用大偶周期图上本面与相对面的并。第二项由一次切口及饱和。第三项中每枚二次腿都不能自接，两处标记必在同一根闭迹上，每处的两个指派给出四倍，见[同一读法](tiling.md#缺一枚外腿与缺一枚内腿)。先在分离区使用。去标记间的对角可先把根在其小邻域平移平均，终窗同移，放大为统一光滑正包络，按[宽纪录上的两座分离窗](../nullcone/wide.md#共同编号与单圈的测度)取同圈的三枚标记。根与任一标记间有固定间隙，按[开根换算](../insert/sample.md#真空圈的大小)和所引无原子性，邻近对在上述单位的贡献趋零。

Cauchy 与 $H$ 的假定上界，令 $h(y)=G(w-y)v(y)$，给出
$$
         2 G(w,h)^2\le G(2d)G(h,h).
$$
$G$ 在分离处严格正、光滑，故可取任意非负光滑紧支于 $U$ 的 $h$。优化其倍数，等价地有
$$
       2G(w,h)-G(h,h)\ \le\ \tfrac12 G(2d).                        \tag{3}
$$
这条界对核为线性，既对各正倍数成立，又可在任意正尺度伸缩核之后使用。

## 提取一根幂

令 $F(t)=G(e^{-t})$。由正 Yukawa 混合与宽纪录，$F$ 递增，$1\le\lambda=\limsup_{t\to\infty} t^{-1}\log F(t)\le\rho<2$。对小正数 $\epsilon$ 取
$$
   W_{\epsilon,T}(t)=
              e^{-\lambda t+\epsilon t-2\epsilon(t-T)_+},\quad
   Z_{\epsilon,T}=\int_0^\infty W_{\epsilon,T}(t) F(t)\,dt .
$$
固定 $\epsilon,T$ 时积分有限。$T\to\infty$ 时趋无穷，因沿上极限点往右长度一的区间已有指数增长。令 $\epsilon$ 趋零并选 $T$ 使 $Z$ 趋无穷。则
$$
            \frac1{Z_{\epsilon,T}}\int_0^\infty
                  W_{\epsilon,T}(t)G(e^{-t}r)\,dt
                          \longrightarrow r^{-\lambda}\quad(r>0).
$$
确实平移积分变量 $\log r$ 后，权比在 $r^{-\lambda}\exp(\pm\epsilon|\log r|)$ 两端之间，有限端点差除以 $Z$ 可略。$0<r\le1$ 时归一积分还至多 $r^{-\lambda-\epsilon}$，$r\ge1$ 时至多一。故 (3) 传给 $G(r)=r^{-\lambda}$。

## 半空间内的正测试

把根移到零，取 $U=\{y_1>1\}$。先令 $1<\lambda<2$，$a=(3-\lambda)/2\in(1/2,1)$。取正密度
$$
              h(y)=\frac{|y|^{-3}(y_1-1)^{-a}}
                                    {2\pi\,\mathrm B(a,1-a)}
                           \quad(y\in U).
$$
它在 $U$ 的势等于 $G(y)$。给出计算。单位球反演 $z\mapsto z/|z|^2$ 将 $U$ 映到球心 $e_1/2$、半径 $1/2$ 的球。反演并对该球平移伸缩，$G(y,h)/G(y)$ 化成
$$
       \frac1{2\pi\,\mathrm B(a,1-a)}
         \int_{|q|<1}\frac{|p-q|^{2a-3}}{(1-|q|^2)^a}\,dq ,
                          \qquad |p|<1 .
$$
以 $p$ 为心沿一条直线积分，记正反向到球面的距离为 $u,v$。正向径向积分为
$$
 \int_0^u t^{2a-1}[(u-t)(v+t)]^{-a}\,dt
     =a\,\mathrm B(2a,1-a)\int_0^{u/v}s^{a-1}(1+s)^{-2a}\,ds .
$$
等式可先令 $t=u r$ 在 $u/v<1$ 展开二项式并逐项作 Beta 积分，再按实解析延拓。反向交换 $u,v$，两项用 $s\mapsto1/s$ 合计为 $a\,\mathrm B(2a,1-a)\mathrm B(a,a)=\mathrm B(a,1-a)$。对半个单位球面方向积分，所求比值为一。

因而 $G(h,h)=G(0,h)$。先沿切向两坐标积分，再沿法向积分，得到
$$
  \frac{G(0,h)}{G(2)}
      =\frac{2^\lambda\mathrm B(1-a,\lambda+a)}
               {(1+\lambda)\mathrm B(a,1-a)}
      =\frac{\sqrt\pi}
                {2\Gamma(1+\lambda/2)\Gamma((3-\lambda)/2)}
      >\tfrac12 .
$$
末比在 $\lambda=2$ 为 $1/2$，分母中的两 Gamma 因子乘积由对数凸性随 $\lambda$ 递增。用渐增光滑截断从 $U$ 内逼近 $h$，单调收敛即违反 (3)。

$\lambda=1$ 时用平面 $y_1=b$ 上的概率密度 $b/(2\pi |y|^3)$，$1<b<2$。反演化为半径 $1/(2b)$、球心 $e_1/(2b)$ 的均匀球面势，球内及球面取常数，故其在原平面上的势仍等于 $G(y)$。直接积分给 $G(0,h)=G(h,h)=1/(2b)>G(2)/2$。先作切向光滑截断，再在法向以趋窄的光滑概率窗卷积，可在 (3) 使用。能量由两点切向距离倒数支配，在平面局部可积。至此证得 (1)。

## 缺口

要按本页排除饱和，足以证明单圈三点不超过单份 Wick 值，或只对 (2) 第三行的半空间二次型证明相同上界。平面内双荷的实根检验无法直接读三枚不共面的零方向。即使另有全色磁链，纯三张量的连通项也没有由它确定。用双根处增加一份单点异向惩罚时还须注意，格点无迹插入按 $b_R$ 除过，零点间隙只知趋零，不可直接对零点间隙的不等式求导。
