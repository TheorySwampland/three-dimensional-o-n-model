# 从细格到冻结格的全荷公式

**研究推导，待复核。** 保留真实 GG 的质量平方平移 $t$ 和物理单位。固定 $\kappa,d$，$\epsilon=d5^{-N}$、$g=e\sqrt\epsilon$。记 $m_{b,N}(t)$ 为格步率 $M_{b,N}(t)$ 除以 $\epsilon$。$d_n(b;t)$ 读[时间整周期相对零周期的代价](strand.md#结论)，可以固定另两周期为零，也可对它们求和。$E_b$ 是[连续二维变分数](classical.md#连续的变分数)。

## 结论

令 $E_{a,b}$ 为二维无限正方格的[同一格点能量](classical.md#任意格点荷的共同线性界) $\mathcal I_a$ 在总磁通 $2\pi b$ 下的下确界。允许 $0<a<\infty$。取实标量 $w\ge0$、圆周键 $U$、实面 $F$，在某个有限集外恰为 $(1,1,0)$，$e^{iF}=U(\partial p)$。以下两个端点都对所有非零 $b$ 一致，
$$
   \boxed{\qquad
        E_{a,b}/E_b\longrightarrow1\quad(a\downarrow0),
        \qquad a^2 E_{a,b}/|b|\longrightarrow2\pi^2
                                           \quad(a\to\infty).
      \qquad}                                                      \tag{1}
$$
固定 $t_+<4\kappa$，$t\le t_+$，写
$$
        \lambda=\sqrt{1-t/(4\kappa)},\qquad a=\lambda\epsilon .
$$
则有
$$
 \boxed{\quad
  \lim_{e\downarrow0}
    \sup_{\substack{N\ge1,\ t\le t_+\\ b\ge1}}
        \left|\frac{e^2 m_{b,N}(t)}{\lambda^2 E_{a,b}}-1\right|=0 .
       \quad}                                                      \tag{2}
$$
相应周期结论是
$$
 \boxed{\quad
  \lim_{e\downarrow0}
   \sup_{N\ge1,\ t\le t_+}
    \ \lim_{\eta\downarrow0}\limsup_{n\to\infty}
     \sup_{1\le b\le\eta n^2}
       \left|\frac{e^2 d_n(b;t)}{n\epsilon\,\lambda^2 E_{a,b}}-1\right|=0 .
        \quad}                                                     \tag{3}
$$
各层按相应共同容许偶环面送体积，允许原配平反项或先冻结，(2) 也允许各自的左右热端点。特别在固定荷时，上下两条极限线张力与原层单极率有相同弱电荷主项。没有在给定非零电荷上先断言线张力极限存在。若改为许可窗内的 $e$ 留在有界段，同时 $g\to0$ 且 $e/\sqrt\lambda\to0$，亦有相同结论，按满足这两条的小参数列读取。

(2) 含三种区域。在 $a\downarrow0$ 由[连续主项](uniform.md#改变真空单位)给出 $e^2 m_{b,N}\sim\lambda^2 E_b$，当 $a$ 为正有限数时需用格点变分数，而 $a\to\infty$ 时有
$$
             e^2\epsilon^2 m_{b,N}(t)/|b|\longrightarrow 2\pi^2 .
$$
因此原层率并不在固定格距一直随 $-t$ 线性增长。

## 格点变分数

在所有格距，$E_{a,b}$ 对称、次可加。试探平移到互离支撑即可。$I_{a,n}(b)$ 表横向正方环面长 $n$ 上的下确界。对每个固定 $a>0$ 有
$$
       \frac{I_{a,n}(b_n)}{E_{a,b_n}}\longrightarrow1
                \quad(1\le |b_n|=o(n^2)).
                                                                    \tag{4}
$$
证明时整数不随连续参数作变更。先将标量投影到闭单位圆盘，逐站取非负规范。若 $a\ge1$，由[逐键角界](network.md#一枚胞的能量)得
$$
         \|d\theta\|_2^2
          \le C_\kappa\left(\sum_l|D_Uw(l)|^2+
                                      a^2\sum_x(1-w_x^2)^2\right).
$$
故 $2\pi\|m\|_2\le\|F\|_2+\|d\theta\|_2$ 和 Cauchy 给
$$
        \mathcal I_a\ge\frac{2\pi^2\sum m^2}{a^2+C_\kappa}
                        \ge\frac{2\pi^2 |b|}{a^2+C_\kappa}.
$$
取 $w=U=1$，在 $|b|$ 张互异面置 $m=\operatorname{sgn}(b)$，有上界 $2\pi^2|b|/a^2$，对环面只需 $|b|\le n^2$。这给 (1) 第二式。$a\le1$ 时用[格点共同正下界](classical.md#任意格点荷的共同线性界)。故每个固定 $a$ 都有 $E_{a,\infty}:=\inf_{b\ge1} E_{a,b}/b>0$。

对固定 $b$，把有限支撑试探放入大环面即得 (4) 上界。反向在能量有界的环面中分别选横纵各一条周期格线，使线上 $\sum(1-w)^2+\sum|\theta|^2\le C_a\mathcal I_a/n$，按平行线平均即可。沿这两条线展开为正方形，边界重复一份，原来的面各有一份。外部全填 $w=U=1$，新增跨边界键也为一。接缝外的新增面通量取边界键主角的有向贡献，相对边上同一主角各出现一次且符号相反。故新增总通量为零，新增能量至多 $C_{a,\kappa}\mathcal I_a/n$，这里线上势能也可一同选小。由此得反向。对任意给定的 $n$ 和任意构形，先按两个方向各复制 $j$ 遍再展开，新增代价只是 $O_{\rm cfg}(j)$，故
$$
                       I_{a,n}(b)\ge E_{a,\infty}|b| .
$$
当 $|b_n|\to\infty$，下界现由次可加性得到。选一份固定的近最优单位荷费用的有限支撑试探，用互离副本及一个固定有界余数填入环面即得上界。$|b_n|=o(n^2)$ 足以铺下任何这样的固定形状，故 (4) 成立。

为得 (1) 第一式，固定荷下界由[格点插值 (4)](classical.md#固定荷的精细下界)给出，可先把每个紧支试探放入任意大的环面。反向取连续试探，沿格边积分势、格面积分曲率，格点取标量值，再转为非负规范。纯规范外区的键变为一，格能趋于连续试探能量。对所有荷一致的下界使用[共同斜率 (8)](classical.md#所有格距的斜率)，上界用次可加性并固定一份单位荷费用充分接近 $E_\infty$ 的试探，如[统一所有整数荷](vortex.md#统一所有整数荷)。这就给 (1)。注意若 $a'/a\to1$，则全部这些格能比都趋一，不论格距和荷是否固定，直接比较三项系数即可。

## 偏粗格距的定量估计

先暂时用裸参数
$$
       \lambda_{\rm B}^2=1-\frac{t+\delta m/\epsilon^2}{4\kappa},
       \qquad a_{\rm B}=\lambda_{\rm B}\epsilon,
                   \qquad s=\lambda_{\rm B}^2\epsilon/e^2 .
$$
若 $a_{\rm B}\le1$，用[任意整数表估计 (1)](network.md#结论)。另有如下补充。若 $a_{\rm B}\ge1$，将该页 $sH_{a_{\rm B}}$ 写成
$$
     u\,\widetilde H,\qquad
          u=s/a_{\rm B}^2=1/g^2,\qquad
          \widetilde H=a_{\rm B}^2H_{a_{\rm B}} .
$$
则该页 (1) 的左、右相对误差可分别取
$$
            C\log^4(2u)/u,\qquad C\log(2u)/u,                      \tag{5}
$$
对 $u$ 充分大成立，常数与 $a_{\rm B}\ge1$ 无关。具体改动如下。

* 记 $A=a_{\rm B}$。[配分上下界 (2)](network.md#一枚胞的能量) 对 $v\widetilde H$、$v\ge1$ 分别换成
  $(C A^{-5}v^{-2})^{n^3}$ 和 $(C^{-1} A^{-5}v^{-2})^{n^3}$。因为 $\widetilde H$ 控制 $A^4\sum(1-w^2)^2+A^2\sum\theta^2+\sum F^2$ 乘共同正数。下界分别取 $|1-w^2|\le1/(2A^2\sqrt v)$、$|\theta|\le1/(A\sqrt v)$、$m=0$。所以棋盘式的每胞价格至多 $C\delta^{-2}$，$A$ 的幂相消。
* [整数面计数](network.md#与外荷或非零周期相连的整数面)中每张非零面有固定代价。过渡层按邻近的原势、键和面能量控制，角的平方费用乘 $A^2$、径向偏差平方乘 $A^4$ 仍有共同常数。故 (4)–(5) 用该页的 $a=1$，取 $L\asymp\log(2u)$ 即可。
* 在[标量比例变换](network.md#以正标量比例送入指定扇区)中，按新能量每站控制 $C/u$。该页 (7) 给 $B-A_{\rm mom}=O(1/(uA^4))$，其中 $A_{\rm mom}$ 是模长平方均值，其余矩与一之差至多 $C/u$。以 $1/u$ 为最小比例，(8) 的 Jacobian 与梯度改动仍在 (5) 内。

于是任何 $a\ge c>0$，$g\downarrow0$，用[反项 $\delta m=O(g^2)$](../diagonal/counterterm.md#由局部相互作用限制二次系数)可把 $\lambda_{\rm B},a_{\rm B}$ 换回 $\lambda,a$。因为 $\lambda_{\rm B}^2/\lambda^2=1+O(g^2/a^2)$。在这一段 (5) 的误差系数允许依赖 $c$，适用 $a_{\rm B}<1$ 时用原 (1)。

## 读出两种率

对无外荷、给定轴向周期 $b$，无论另两周期为零或自由，
$$
                  J_a(\mathcal A)=n I_{a,n}(b).                     \tag{6}
$$
按各时间层保留横向能量得下界。横向试探静态重复，时间键为一、混合实面为零，得反向。(6) 与 (4) 即给 (3) 在 $a$ 有正下界时的断言。固定层送体积时，(4) 对每列 $b_n=o(n^2)$ 的陈述等价于 (3) 中先取 $\limsup_n$、再取 $\lim_{\eta\downarrow0}$ 的形式。

对两点荷 $b,-b$ 间距 $r$，同一横向位置，周期全自由。固定 $r$ 先令 $n\to\infty$。任一引线的时间截面周期为连续 $r$ 张上的 $k+b$ 及其余 $n-r$ 张上的 $k$。若 $k\ne0$，能量至少 $(n-r) E_{a,\infty}$，故对固定 $r,b,a$ 取下确界时最终可排除它。于是
$$
       \liminf_n J_a(\mathcal A)\ge r E_{a,b},\qquad
       \limsup_n J_a(\mathcal A)\le r(E_{a,b}+\nu)+C_{a,b,\nu}
                        \quad(\nu>0).                              \tag{7}
$$
后式取一份有限支撑试探，在恰好 $r$ 层重复，外部置真空。其横向整数面和为 $b$，在两端各用一张有限整数流把这些面对应的端点归并到指定点，所需整数流存在因正负差的总和为零。其余混合面的实角只来自端部相邻两层的键差，费用与 $r$ 无关。代回[全荷表估计](network.md#结论)先送体积，再送 $r\to\infty$、$\nu\to0$，物理单位除以 $\epsilon$，得 (2) 在 $a$ 有正下界时的断言。每个固定 $e,N,t$ 可先逐个 $b$ 作 (7)，最后的误差中不出现 $b$，故允许统一取上确界。

## 与细格结论相接

余下只需 $a\to0$。由[真空单位变换 (3)](uniform.md#改变真空单位)及本页 (1)，已得 (2)。对 (3) 的上界，固定参数先送 $n$，有界荷用[单线插值 (1)](strand.md#结论)，发散荷用[稀薄背景 (3)](strand.md#结论)。后者的 $h_{*,N}$ 是 $\inf_{j\ge1}\epsilon m_{j,N}/j$，由 (2) 及 (1) 仍给所需上界。

下界用[正概率的分量周期估计 (4)](value.md#正概率中的周期)。按[提前停止](uniform.md#改变真空单位)改用 $\epsilon'=a$，$e'=e/\sqrt\lambda$，物理边长为 $n a$。在这些单位下原细格 $\delta m$ 仍是同一有界轨道给出的反项。对任一固定比例 $0<\beta<1$，任取该处所许的 $v$，即有
$$
        \liminf_n\inf_{b\ge1}
               \frac{e^2d_n(b;t)}{n\epsilon\lambda^2 v(b)}
                             \ge \beta .
$$
这里 $\Pr(K=0)\to1$ 用三轴同一估计，时间周期为零的分母也趋一。对 $b$ 有界用[截断下界 (7)](classical.md#有界截断与额外斜率)，对大 $b$ 用[单位荷斜率 (8)](classical.md#所有格距的斜率)。与 (1) 合并再将比例送到一，得 (3)。若冻结或另加趋零质量误差，以上下紧邻的两个 $t$ 用[周期质量序](strand.md#回到谱率)夹住，$\lambda$ 亦可任意接近。提前停止的高度恰在取整分界时，两侧均可先选相应整数高度，容许盒边长取共同倍数。

这里 (6)–(7) 只连接同一格距的两种谱或热力学率。把点位置先固定在物理空间再去格距仍须使用[定标点单极的质量](vortex.md#结论)，不能从固定层任意荷表公式直接跳过点源的自能与幂次归一化。
