# 两套实际格距给出的时钟只有一份实时间幂

**研究推导，待复核。** 取[同一物理格距的两侧形式读数 (2)](align.md#两侧的检测柱)，$\tau=\log a$，$\ell=\log b$。$s$ 为原来的小格时刻。仍用原来的实际柱变量 $y$，$S(y)=y+f_s(y)$，$f_s$ 由第 $s$ 层检测柱读取。记 $Z(v,y)=\mathcal Z^{s,v}(y)$。这里的 $\sim$ 是按每个固定次数，目标表权下小于 $C_N w_s^N$ 对全部 $N$；$v$ 在任意预定紧区间时一致。

## 两个时间位移

取 $x_A=x_s$、$x_D=x_{s+\tau}$ 为[同时生成的两边](twin.md)的真实检测柱值。$\Lambda_s(y)$ 是[联合链的换基](align.md#两侧的检测柱)。令
$$
                 T(y)=x_D-x_A+\Lambda_s^{-1}(y).
$$
有
$$
 \boxed{\begin{aligned}
           Z(v+\ell,y)&\sim Z(v,S(y)),\\
           Z(v+\tau,y)&\sim Z(v,T(y)),\\
                   TS&\sim ST .
 \end{aligned}}                                                       \tag{1}
$$
第一行是[同一轴的平移](germ.md#一次粗化)。第二行先在联合式代入 $\Lambda_s^{-1}(y)$，再在两条**同规则**的真实轴之间用[整张表的 Whitney 式](magjet.md#定义与结论)。说明 $|x_D-x_A|=O(w_s)$。两侧零次是同一格长轴的实际磁读数，在固定偏移间有 $O(w_s)$ 的差，由[实际表的时间导数 (3)](actual.md#截断的数表曲线)及[实际速度的有效段](../precision/depth.md#实际速度的有效段)。此时 $w(s+\tau)\le C w_s$。两端的柱都趋于 $Q$ 的同一固定字母律读数。因[全部方向的磁切线 (1)](frame.md#结论)有共同的可逆 $P$ 行，用一次 Whitney 式加二次余量便给所需上盖。这样可以在[有界系数的环](germ.md)中作第二行。最后分别在 $v=0,\ell,\tau$ 比较，得 $Z(0,TS)\sim Z(0,ST)$，$P Z(0,\cdot)$ 的一次可逆且两输入零次为 $O(w_s)$，故可用形式逆，得末行。

## 先扣除一份时钟

用[实时间幂](power.md#构造)写 $S^{[t]}$，置
$$
       H(v,y)=Z(v,S^{[-v/\ell]}(y)),\qquad
                   R=S^{[-\tau/\ell]} T .
$$
由 (1) 及[可交换映射](power.md#可交换映射)有
$$
              H(v+\ell,y)\sim H(v,y),\qquad
              H(v+\tau,y)\sim H(v,R(y)).
                                                                    \tag{2}
$$
取固定检测行 $P$，令
$$
                    H_0(y)=\ell^{-1}\int_0^\ell P H(v,y)\,dv .
$$
其一次有共同逆。事实上实时间幂的零次为 $O(w_s)$，一次为 $1+o(1)$，后一式由该处的线性分块或只看总次数一和 $O(w_s)$ 尾。由[相位的一次式 (1)](frame.md#结论)，$P[\mathcal Z^{s,v}]_{1,T}$ 的极限在整个紧区间是同一个可逆矩阵。故 $H_0$ 的一次也有同一极限。将 (2) 第二式积分，第一式给左侧积分等于未移位的积分至 $\sim$，故 $H_0\circ R\sim H_0$。一次逆立即给 $R\sim\mathrm{id}$，于是
$$
 \boxed{\qquad
       T\sim S^{[\tau/\ell]},\qquad
       H(v+\tau,y)\sim H(v,y).
       \qquad}                                                       \tag{3}
$$
这里先扣掉了整个 $S$ 的时间幂，故 (3) 的小量是任意速度幂，而非只能提取一个漂移因子。至此还没有使用两种倍率的对数比为无理数。
