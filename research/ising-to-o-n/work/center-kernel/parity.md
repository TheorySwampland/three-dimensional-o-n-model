# 两个方向只留奇偶的连续截面

## 设定和目标

在[穿层次数截面](../infrared/number.md)中，改用两条实直线上的热核。保留这两个坐标的绝对值，每点各轴只再记一个奇偶标签，左、右仍严格条件独立。下面的判据不再使用不可观测状态上的任意延拓，且在真实预测耗散以外，只需处理奇偶标签的一项权重差和一项条件方差。

沿用[两个独立的端场方向](masked.md#设定)及[层间布朗桥](heat.md)。横截面为 $I$，固定 $\beta>0$，场在 $T,U,Y$ 轴的分量为 $bLT+bRU$，$L,R$ 分别支在所考察区间左右，$b>0$。其余轴上场任意。置 $F=L\cdot Y,\ H=R\cdot Y,\ \gamma=\mathbb E(FH)$，$m_{k,i}=\mathbb E T_{k,i}$。固定一步 $t=k+s,\ 0<s<1$，切口状态写为
$$
       z=(r,v,y,\ldots),\qquad
       r_i=|T_i|,\quad v_i=|U_i|,\quad y_i=Y_i,
       \qquad d=(d^T,d^U)\in\{0,1\}^{2I}.
$$
这里的实数是布朗桥在时刻 $t$ 的相应坐标，故 $r_i,v_i$ 取遍正半轴。$d$ 按模二相加。记 $i$ 处只翻转 $T$ 标签的单位向量为 $\delta_i$，写 $d^i=d+\delta_i$。下文 $\mathcal E$ 取两个总次数均偶的标签，$\mathcal O$ 取 $T$ 总次数奇、$U$ 总次数偶的标签。

## 一　正的奇偶截面

在[连续切口](heat.md#一连续切口)的左右热卷积 $l_s,r_s$ 中，对桥上的每个 $T,U$ 符号作均匀 Fourier 变换。为避免与 $r$ 混淆，所得函数记 $p_d(z),q_d(z)$。例如
$$
   p_d(z)=2^{-2|I|}\sum_{\sigma,\tau\in\{\pm1\}^{I}}
      \sigma^{d^T}\tau^{d^U}\, l_s(\sigma r,\tau v,y,\ldots).
$$
左端插入 $F$，右端插入 $H$，分别记 $p_d^F,q_d^H$。有
$$
      p_d,q_d\ge0,\qquad |p_d^F|\le \|F\|_\infty p_d,\qquad
                       |q_d^H|\le\|H\|_\infty q_d .
$$
事实上对一个实坐标，热核在两侧的奇偶系数为
$$
 p_s^\epsilon(r,r')
   =\left(\frac\beta{2\pi s}\right)^{1/2}
     e^{-\beta(r^2+(r')^2)/(2s)}
        \begin{cases}
          \cosh(\beta r r'/s),&\epsilon=0,\\
          \sinh(\beta r r'/s),&\epsilon=1 .
        \end{cases}
$$
两者均非负。在 $2\,dr'$ 下同一标签的这些核满足热半群公式，由两条全线上的热核相乘后对中间符号取平均得到。同层的 $T,U$ 边权与场按指数级数展开，每点只要求入射奇偶和为零。其它分量仍保留真实坐标和实指数，故每项非负。$F,H$ 都不使用这两组符号，给出分子界。

由此对真实的 $Y$ 读数，切口律是以 $p_d q_d$ 为密度的正概率，左右严格条件独立。令 $\int$ 表示在 $r,v$ 上逐坐标用 $2\,dr_i,2\,dv_i$，其它坐标用 Lebesgue 测度，再除以公共配分。这一配分已按热核去掉常数。记
$$
   A_d=p_d^F/p_d,\qquad C_d=q_d^H/q_d,\qquad
      x(t)=\sum_{d\in\mathcal E}\int p_dq_d A_d^2,\quad
      y(t)=\sum_{d\in\mathcal E}\int p_dq_d C_d^2 .
$$
实际连通柱上各个合法标签在半轴内部均有正权，因为任一偶数个标号可由半柱内路径配成对，左侧的奇数个 $T$ 标号还可配至正场。右半柱无 $T$ 场，故 $q_h=0$ 于 $\mathcal O$。同理左半柱要求 $U$ 总次数偶。由正截面，
$$
   \sum_{d\in\mathcal E}\int p_dq_d A_d C_d=\gamma,\qquad
             x(t)y(t)\ge\gamma^2 .
$$
$x$ 不增、$y$ 不减，允许经过整数层时标签有变化。在同一步内
$$
 \boxed{\qquad
       -\beta x'(t)=\sum_{d\in\mathcal E}\int p_dq_d|\nabla A_d|^2 ,
       \qquad
        \beta y'(t)=\sum_{d\in\mathcal E}\int p_dq_d|\nabla C_d|^2 .
 \qquad}                                                             \tag{1}
$$
证明用连续两个切口的半群组合，在各开步上按[热核耗散](heat.md#一连续切口)逐标签计算。偶坐标有 Neumann 边界，奇坐标的两侧核在零点同时线性消失，商连续。更具体地，奇核先除去该坐标，得到光滑偶函数，且半柱有配对时分母仍正。因此分部积分没有零端项。在任一闭子段，除去每个奇坐标因子后的核，其对数梯度至多线性增长，因原层坐标有界且 $\coth x-1/x$ 在正半轴有界。故无穷端由高斯尾处理。跨整数层的单调性只需正转移的条件 Jensen，同层边对两个标签可用上述奇偶条件正连接。

## 二　旋转与标签变化

令 $D_i=r_i\partial_{y_i}-y_i\partial_{r_i}$。将左半图及热核的终值同时在 $T,Y$ 平面转动，符号 Fourier 变换给
$$
       -b p_d^F=\sum_i D_i p_{d^i},\qquad
                      0=\sum_i D_i q_{h^i}\quad(h\in\mathcal O).
                                                                         \tag{2}
$$
因为在完整球面转动中 $Y$ 的速度为 $T$，$T$ 的速度为 $-Y$，桥上的微分在第 $i$ 点为 $\sigma_i D_i$。右半图在此转动下无场变化。对每个 $h\in\mathcal O$ 任取函数 $B_h(z)$，有
$$
 \begin{aligned}
 b\,x(t)
  ={}&\sum_{d\in\mathcal E,i}\int p_{d^i}q_d D_i A_d\\
     &+\sum_{h\in\mathcal O,i}\int p_h (D_i q_{h^i})
                                         (A_{h^i}-B_h).
 \end{aligned}                                                        \tag{3}
$$
第一式乘 $q_d A_d$ 分部积分即可，每个 $r_i=0$ 处至少有一侧标签奇，故乘积为零。第二式说明可逐个 $h$ 逐个 $z$ 减去 $B_h$，只须其各项可积。

下文限 $1/4\le s\le3/4$。写
$$
  w_{di}=1+r_i^2+y_i^2+\mathbf1_{\{d_i^T=1\}}\frac{|y_i|}{r_i},
 \qquad W_{hi}=q_{h^i} w_{h^i i},\qquad
         S_k=\sum_{i\in I}(m_{k,i}+m_{k+1,i}).
$$
有
$$
  |D_i q_d|\le C_\beta q_d w_{di},\qquad
     \sum_{d\in\mathcal E,i}\int p_{d^i}q_d w_{di}\le C_\beta S_k .       \tag{4}
$$
第一式用单热核公式，公共高斯因子对转动的导数为零，终值坐标模至多一，奇核多出 $\coth x\le1+1/x$。对第二式，先有精确关系
$$
       \sum_{d\in\mathcal E}\int r_i p_{d^i}q_d
                            =(1-s)m_{k,i}+s m_{k+1,i}.
$$
这是在原始完整布朗桥上插入 $T$ 后对符号求和。将左侧的 $r_i$ 换成 $w_{di}$ 只需损失固定倍数。确实，保留相邻两真实层上各点的振幅及所有其它分量，先固定两个半柱中的奇偶展开。第 $i$ 点 $r_i$ 的因子正比于
$$
      e^{-\beta r_i^2/(2s(1-s))}
                   \sinh(a r_i)\cosh(c r_i),\qquad
                     0\le a,c\le4\beta ,
$$
因为该点恰有一侧奇。其余坐标中 $y_i$ 是均值有界、方差有界的独立高斯。对 $a>0$ 先除去 $a$，则 $1,r_i^2,1/r_i$ 的三个积分均一致有界，$r_i$ 的积分有统一正下界。$a=0$ 时该权为零。这也处理了 $w$ 的唯一奇性。

## 三　无需选择奇标签延拓的界

定义
$$
 \begin{aligned}
  \mathcal R(t)&=\sum_{d\in\mathcal E,i}\int
         [p_{d^i}-p_d]_+\,q_d\,
                  |\nabla_{r_i,y_i} A_d|^2,\\
  \mathcal J(t)&=\tfrac12\sum_{h\in\mathcal O}\int
          \frac{p_h}{\sum_i W_{hi}}
               \sum_{i,j} W_{hi} W_{hj}\,(A_{h^i}-A_{h^j})^2 .
 \end{aligned}
$$
零权项取零。则
$$
 \boxed{\qquad
           b^2 x(t)^2
            \le C_\beta S_k\,[ -\beta x'(t)
                                   +\mathcal R(t)+\mathcal J(t)] .
 \qquad}                                                             \tag{5}
$$
取 $B_h=\sum_i W_{hi}A_{h^i}/\sum_i W_{hi}$，式 (3) 最后一项的模由 (4)、Cauchy 和条件方差公式至多为 $C_\beta\sqrt{S_k\mathcal J(t)}$。第一项用 $|D_i A_d|\le \sqrt{w_{di}}|\nabla_{r_i,y_i} A_d|$，再用 $p_{d^i}\le p_d+[p_{d^i}-p_d]_+$，由 (1)、(4) 得 (5)。也允许将正部内的 $p_d$ 换成任意固定倍数 $C p_d$，在真实耗散前同样乘 $C$。

在[显著双端样本](../infrared/hodge.md#两个不同平面的整体旋转)上，取中段内部的一个非整数中点。若 $x$ 在该点至少为 $\gamma$，则令 $J$ 为中段左半中各完整步的中间一半之并。由 (5)、Cauchy 及 $\sum_k S_k\le C n^2\gamma/b_n$，
$$
       \int_J\frac{\mathcal R(t)+\mathcal J(t)}{x(t)^2}\,dt
                                        \ge c\, b_n/\gamma .           \tag{6}
$$
事实上 $|J|\asymp n$，且 $\int_J(-x')/x^2\le1/\gamma$。若 $y$ 在该点较大则对 $U$ 轴作镜像。在这里，真实梯度的异常只可能藏在奇偶权比过大处，而 $\mathcal J$ 只看同一奇标签的两个翻转之间的差。高次数自身已全部积分掉。尚未控制这两项。
