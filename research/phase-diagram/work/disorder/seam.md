# 真实温度导数中的两张切面与严格正项

研究推导，待复核。三维最近邻球面，固定有限 $N\ge2$，严格零场，偶周期边长 $L\ge4$。选时间方向和一张自旋二维平面，令 $T$ 在这张平面作直角转动，在正交补取零，$P=T^*T$。写 $K=\mathbb E W^2$，也即跨越一张时间切面加总角度时对数配分的负二阶导数，见[立方绕数](../thermal/winding.md)。以下对全部真实键一起作温度微分。

## 结论

沿时间轴切两刀，间隔 $L/2$。点切时保留两层全部自旋，键切时每条切开的键只保留一枚实高斯观测。两种记录分别记为 $s,b$，各自有半环振幅 $F$，记录律正比于 $F^2$ 乘相应基准律。令 $J$ 是只在第一张切面上作共同转动 $e^{uT}$ 的导数，置
$$
          S=J\log F,\qquad B=-F^{-1}J^2 F .
$$
加下标 $s,b$ 区别两次切法。各有 $\mathbb E S^2=\mathbb E B=K$。记 $U_s$ 为两张点切面内的全部水平键的点积之和，$U_b$ 为跨越两张键切面的全部竖键的点积之和，均不含 $\beta$。协方差中按原自旋与该次记录的联合律读取。则
$$
 \boxed{\qquad
       \frac2L K'
            =\mathbb E\|\nabla S_b\|^2+
                    \operatorname{Cov}(B_b,U_b)
                   +\operatorname{Cov}(B_s,U_s).
       \qquad}                                                       \tag{1}
$$
$\nabla$ 是对两张键切面的所有高斯实坐标作的欧氏梯度。点切面项也等于 $\operatorname{Cov}(S_s^2,U_s)$。

设当前 $\beta$ 有序，$m=m_*(\beta)$，$\rho$ 为体刚度，$a$ 为无限体积的一个近邻点积均值。$L$ 沿二次幂。则
$$
 \boxed{\qquad
     \liminf_L \mathbb E\|\nabla S_b\|^2
       \ge \frac{4 m^2}{N}
        +\frac{32(\rho-\beta m^2)^2/N^2}
                  {2\beta+(4\beta^2/N)(1+a-2m^2)} .
       \qquad}                                                       \tag{2}
$$
只使用整个切面的转动会给 $\rho^2$ 量级。这里第一项来自只转动观测的层平均，其计算需要一项带方向的相邻两层相关，见 (6)。在有序区，(1) 左侧趋于 $4\rho'/N$，由[周期能量与绕数 (1)](../thermal/excess.md)和[二阶绕数极限](../thermal/winding.md)可知。特别，若某有序分支有有限右端，在从内侧趋向该端的区间上，
$$
       \liminf_L
       \frac{-\operatorname{Cov}(B_b,U_b)
                    -\operatorname{Cov}(B_s,U_s)}{\rho}
$$
的正部必须有发散的温度积分。事实上由[刚度的连续消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#结论)，此时 $\log\rho$ 趋于负无穷。故只要把上式的正部控制在一个过端点可积的函数下，就能排除该端点。这里未得所需的单侧界。

## 两种切法

点切使用[整层似然](../thermal/layer.md)的两层。$F_s$ 为这两层之间半环的固定端点配分，两端层内的水平键各计一半，另外半环给相同函数。基准律为两层球面先验。若两端层内水平键的强度一起从 $\beta$ 改为 $t$，振幅只乘 $\exp((t-\beta)U_s/2)$，且 $J U_s=0$。

键切将两刀都放在键中间，每条被切键 $xy$ 用
$$
          e^{t s_x\cdot s_y}
             =e^{-t}\int e^{z\cdot(s_x+s_y)}\,d\gamma_t(z)
$$
表示，$\gamma_t$ 是协方差 $t I_N$ 的中心高斯。$F_b$ 为一侧半环的配分，每个切开的端点放入对应的 $z\cdot s_x$，其余内部作用不变。两半环相同，基准律为全部这些高斯的乘积。去掉共同标量后，振幅不含 $t$。在 $t=\beta$，给定原自旋，每一个 $z$ 独立，均值 $\beta(s_x+s_y)$，协方差 $\beta I_N$。

两种记录上，转动第一张切面的一侧恰给扭角配分。角 $u$ 的比为
$$
           \frac{\int F(\omega) F(e^{uT}\omega)\,d\gamma(\omega)}
                       {\int F^2\,d\gamma}
$$
其中只转第一层。故用角导数的反对称性即得 $\mathbb E S^2=\mathbb E B=K$。改变各切面参数 $t$ 时仍成立。

点切面对 $t$ 的微分只给 (1) 的末项。键切面记 $F=F_b,f=\log F$，并置 $c=2L^2$，则
$$
         \Delta F=c F,\qquad \Delta JF=c JF .
$$
第一式因每个 $z$ 对应一个单位自旋，第二式因转角和 Laplace 算子交换。对 $\int(JF)^2/\int F^2$ 用高斯热方程求导，两次 $c$ 抵消，得
$$
  \partial_t K
   =\mathbb E\|\nabla S\|^2
      +2\mathbb E S\,\nabla S\cdot\nabla f
      +\operatorname{Cov}(S^2,\|\nabla f\|^2).
$$
注意中间项。因 $J\|\nabla f\|^2=2\nabla S\cdot\nabla f$，角分部把后两项合成
$\operatorname{Cov}(-J S-S^2,\|\nabla f\|^2)$。给定两张高斯记录后两个半环独立，$\|\nabla f\|^2$ 恰为 $U_b$ 的条件均值。故键切面的导数为 (1) 前两项之和。这些有限图微分可由指数矩支配。

也可把键切面协方差完全换成角分数平方的读数，
$$
       \operatorname{Cov}(B_b,U_b)
           =\operatorname{Cov}\left(S_b^2,\frac{z\cdot\nabla f}{\beta}\right),
$$
这里 $z$ 合并两层。确实在高斯上改用 $z=\sqrt t\,g$，$g$ 为标准高斯，直接求导给出上式右侧加 $\mathbb E[S_b\, z\cdot\nabla S_b]/\beta$。后者等于 $\mathbb E\|\nabla S_b\|^2$，因为 $\Delta(JF)=c JF$ 给 $\Delta S_b+2\nabla f\cdot\nabla S_b=0$，乘 $S_b$ 后在 $F^2\,d\gamma_\beta$ 上分部即可。$z\cdot\nabla f$ 本身非负，由 $f$ 的偶性及凸性得到。这不决定协方差的符号。

在均匀强度处，每张同向切面的导数相同。扭转的位置本身可移到任一切面，使用共同转动即可。两种切法各遍历 $L/2$ 份，覆盖全部键且各一次，得到 (1)。

## 只转高斯层平均

记 $A=L^2$。对第一张键切面上各高斯向量 $z_i$，用 $H$ 表示在这张切面上取平均再重复的投影。写
$$
           D_0=(T H z)\cdot\nabla,\qquad
           D_1=(T(I-H)z)\cdot\nabla,\qquad
           b_j=\mathbb E S_b D_j\log F_b .
$$
两个导数只读第一层，$D_0+D_1=J$，所以 $b_0+b_1=K$。基准高斯对这两个导数分别不变，分部给 $\mathbb E D_j S_b=-2b_j$。两张切面可交换，且第二层转动在 $F_b$ 上给第一层转动的相反导数，因为全局共同转动不改变半环。两个方向的速度逐样本正交。故
$$
       \mathbb E\|\nabla S_b\|^2\ge
          8\left[
              \frac{b_0^2}{\mathbb E\|T H z\|^2}
                +\frac{b_1^2}{\mathbb E\|T(I-H)z\|^2}
              \right] .                                             \tag{3}
$$
以下证明
$$
                       b_0/L\ \longrightarrow\ 2\beta m^2/N .
                                                                    \tag{4}
$$

以 $t$ 重新表示离散时间，$\bar s_t$ 为点层平均，第一张键切位于时刻 $0,1$ 之间。写
$$
     j_t=\sum_{x\text{ 在第 }t\text{ 层}}
                          (T s_x)\cdot s_{x+\mathbf e_1},\qquad
     u_t=(T\bar s_t)\cdot\bar s_{t+1},\qquad
     a_0=\mathbb E (P\bar s_0)\cdot\bar s_1 .
$$
在 $b_0$ 中把两个对数导数分开读作两半环作用导数。亦即由条件独立性，乘积均值可用
$$
              \left(\sum_i (T z_i)\cdot s_{i,0}\right)
              \left(\sum_i(T\bar z)\cdot s_{i,1}\right).
$$
每组层内坐标均用 $i$ 标记。给定原自旋积分 $z$，其协方差项及均值项分别给
$$
                  b_0=\beta A\,a_0-\beta^2 A\,\mathbb E j_0 u_0 .
                                                                    \tag{5}
$$
把时刻 $1$ 至 $t$ 的各点作共同转动，$1\le t\le L-1$。作用的一阶导数为 $\beta(j_t-j_0)$，$u_0$ 的导数为 $(P\bar s_0)\cdot\bar s_1$。故 $\beta\mathbb E(j_0-j_t)u_0=a_0$，代入 (5) 后有
$$
       b_0=\frac{\beta A}L
              \left(a_0-\beta\mathbb E
                     \left[\left(\sum_t j_t\right)u_0\right]\right).
$$

## 相邻两层的带向面积

这里不能只用 $u_0$ 的单层矩。由平移不变性，乘总流后可以将其换成时间平均，且
$$
       \boxed{\qquad
         \left\| L^{-1}\sum_t u_t\right\|_{L^2}
                         \le C_\beta \frac{\log L}{L^2}.
       \qquad}                                                       \tag{6}
$$
事实上置 $v_n=L^{-1}\sum_t e^{-2\pi\mathrm i n t/L}\bar s_t$。由非零频率的[周期高斯支配](../../../ising-to-o-n/work/continuity/periodic.md)，对 $n\ne0\bmod L$ 有
$$
              \|v_n\|_4^2\le \frac{C_\beta}{L^3\sin^2(\pi n/L)} ,
$$
这里取矩模，实虚部分别作零和测试。时间平均中零频项因 $T$ 反对称消失，$n,-n$ 合并后余下项的模至多
$\sum_{n\ne0}|\sin(2\pi n/L)|\,|v_n|^2$。按三角不等式求和即得 (6)。

另一方面 $\|\sum_t j_t\|_2\le C_\beta L^{3/2}$，由同一平面的匀角流方差界，亦即[绕数式 (4)](../thermal/winding.md#用半周期反射从非零频率读出刚度)所用的零频上界。因此 (5) 后的总流项为 $O_\beta(L^{-1/2}\log L)$。由同一周期高斯界，$\mathbb E|\bar s_t-L^{-1}\sum_j\bar s_j|^2\le C_\beta/L$。结合[全图磁化平方极限](../thermal/casimir.md#结论)和轴对称，得 $a_0\to 2m^2/N$，证明 (4)。

最后用高斯条件均值和协方差，
$$
 \begin{aligned}
      A^{-1}\mathbb E\|T H z\|^2&\longrightarrow 8\beta^2 m^2/N,\\
      A^{-1}\mathbb E\|T z\|^2&\longrightarrow
                                    2\beta+4\beta^2(1+a)/N .
 \end{aligned}
$$
因 $1+a-2m^2=\lim\frac12\mathbb E|(s_0-\bar s_0)+(s_{\mathbf e_1}-\bar s_1)|^2\ge0$，第二个分母的差严格为正。将 (4) 和 $K/L\to2\rho/N$ 代入 (3)，得到 (2)。
