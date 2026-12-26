# 流与磁场在同一空间的能量界

采用[共同重构的假设](reconstruction.md)，特别是[二进周期正弦模的方差界 (S)](torus.md)。以下是条件推导，待复核。令 $H$ 为物理时间平移的正生成元，$P_\Lambda=\mathbf1_{[0,\Lambda]}(H)$。对 $f\in C_c^\infty(\mathbb R^2)$，单场在时间零、空间窗 $f$ 上定义于有限能量向量之间的相容矩阵元满足
$$
 \boxed{\begin{aligned}
  \|P_\Lambda j_M^\mu(0,f)P_\Lambda\|
      &\le C\big(\Lambda\|f\|_2+\|\nabla f\|_2+
                               \Lambda^{-1}\|\nabla^2 f\|_2\big)
                                              &&(\Lambda>0),\\
  \|P_\Lambda\Phi^b(0,f)P_\Lambda\|
      &\le C\big(\|f\|_1+(1+\Lambda)^{1/2}\|f\|_2\big)
                                              &&(\Lambda\ge0).
 \end{aligned}}                                                       \tag{1}
$$
这里 $b$ 是内部颜色，$\mu$ 是时空分量。用单槽记为点时间的型，未断言 $j_M^\mu(0,f)\Omega$ 存在。相对于[纯磁空间的两端留白](../../../ising-to-o-n/work/xy-cft/modular/local.md#两端留白)，这里先估计时间平均的板，保留空间涂抹，再在有限能量带上去掉平均。磁场估计不需要另加二点幂律或磁接触项消失。

## 流板的空间平方和

仍在格点上，[稀疏窗估计](slab.md#稀疏放置的体积窗)的证明保留小参数，给出
$$
 \log\mathbb E\exp\Big(\sum_j s_j X_j\Big)
          \le C \sum_j s_j^2 ,\qquad \sup_j|s_j|\le c .                \tag{2}
$$
确实每个胞内至多有固定个中心，其合成波形的范数平方至多为常数乘该胞的 $\sum s_j^2$。由[镜像复制与分频](torus.md#再分横向频率)该胞分摊的代价由同一量控制。有限套网的 Hölder 不改结论。允许同一格胞内空窗及各窗不同的实符号。

每个厚度 $l$ 的板内置一组同尺度 $r\asymp l$ 的窗，单板读数为 $Y=\sum b_j X_j$，中心处处有界重叠，即任一半径 $r$ 的球内至多固定个中心。取 $B=(\sum b_j^2)^{1/2}>0$。沿法向交替镜像排列 $k$ 张板，记各板的净流读数为 $Y_i$。只要每个窗在所属板内，镜像后合起来仍有有界重叠。所以
$$
 \log\mathbb E\exp\Big(c\sum_{i=1}^k\epsilon_iY_i/B\Big)\le Ck ,
                   \qquad \epsilon_i=\pm1 .
$$
进而 $\mathbb E\prod_{i=1}^k|Y_i|^8\le(CB)^{8k}$。将[格点板范数](slab.md#格点板的范数)证明中每板的一枚 $X_i$ 换成 $Y_i/B$，得到合成角流板范数至多 $CB$。头尾截去的板数允许依赖单板的全空间支撑直径，不能依赖总板数。$B=0$ 时直接为零。

取 $\rho$ 光滑非负，支在 $(-1,1)$，积分一。物理宽 $4h$ 的板用
$$
                       u_h(\tau,x)=h^{-1}\rho((\tau-2h)/h) f(x).
$$
空间上按边长 $h$ 作光滑单位分解。每片中心 $x_j$ 的 $f(x_j+h\,\cdot)$ 与相应固定形状切口之积，按二维 Sobolev 嵌入 $H^2\subset C^{0,\alpha}$，$1/2<\alpha<1$，局部范数至多为
$$
 b_j=C\sum_{q=0}^2 h^{q-1}\|\nabla^q f\|_{L^2(B(x_j,C'h))}.
$$
每片连同时间窗以格点尺度 $r=C''h/a$ 表成上一段所用的窗，固定倍数可并入 $C$。有界重叠给平方和。在同一反射空间中先固定 $h$ 和 $f$ 再送格距至零，得
$$
        \|D_{4h}^{\mathcal J}(u_h)\|\le C\sum_{q=0}^2
                        h^{q-1}\|\nabla^q f\|_2.                         \tag{3}
$$
此处任意 $h>0$ 都可用。各格距的支撑边数与外向量的次数不进入常数。使用复测试时分拆实虚部。

## 磁板的实场比较

以下在当前逆温 $\beta_a$ 记 $X_R=\sum_{|x|_\infty\le R}\langle s_0\cdot s_x\rangle$，$R=\lfloor1/a\rfloor$。设 $q_a=a^3 z(a)$，则
$$
 q_a^2 R^3 X_R\le C
$$
由一个固定大磁窗二阶界可见，保留盒内中心区域和全部距它至多 $R$ 的配对即可。由 (S) 及[正弦判据](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#零偏移压强)，上端 $\beta_*$ 的标准柱曲率有界。[Rayleigh 单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)把它传给 $\beta_a$，固定端可先用无偏移锁边再送强度至无穷。由[整盒一臂估计 (5)](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)，当前温度的正边界中心磁化满足
$$
                     W_R\le C (X_R/R^3)^{1/2}
$$
（柱半宽取 $\lfloor R/5\rfloor$）。无须用临界 $X_R$ 代替随温度变化的 $X_R$。

对任意有限支持实向量场 $b_x$，有
$$
 \log\langle \exp(\sum b_x\cdot s_x)\rangle
       \le W_R\sum_x |b_x|+C X_R\sum_x|b_x|^2.                          \tag{4}
$$
先按非负 Fourier 系数将所有方向对齐。沿正幅度 $t|b_x|$ 积分，依[逐点正场次加](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，在每个 $x$ 把半径 $R$ 外的源贡献以 $W_R$ 控制，内部贡献以 $t\sum_{|y-x|_\infty\le R}G(x,y)|b_y|/2$ 控制。二次项求和用核的行和。这也说明 (4) 与场的支撑直径无关。

用同一个 $u_h$ 定义磁板，即在板中插入 $\Phi_a^b(u_h)$，记为 $M$。交替反射对接 $k$ 次，得到 $M_i$。各板支撑互离，式 (4) 直接给
$$
 \log\langle\exp(s\sum_i\epsilon_i M_i)\rangle
 \le C k\left[ |s|\|f\|_1+s^2h^{-1}\|f\|_2^2\right]+k\,o_a(1).
$$
因为一板的系数为 $q_a u_h$，一次、二次和分别使用 $W_R q_a R^3\le C$ 及 $X_R q_a^2 R^3\le C$。Riemann 误差在固定 $f,h,s$ 下与 $k$ 无关，每片只是原片的格点反射与平移。取 $s=(\|f\|_1+h^{-1/2}\|f\|_2)^{-1}$，零窗略去，得
$$
                 \big\langle \prod_i |M_i|\big\rangle\le(C/s)^k
$$
于充分小格距成立。对两端外词在每个固定格距使用其普通上确界即可，该费用与 $k$ 无关。重复[对接幂次的论证](slab.md#格点板的范数)，先在格点上把对接次数趋于无穷，再取格距极限，得
$$
            \|D_{4h}^{\Phi}(u_h)\|\le C(\|f\|_1+h^{-1/2}\|f\|_2).         \tag{5}
$$
因每个固定格距的流词和接触导数都是有限磁角函数，以上磁板估计保留在**共同**反射空间。

## 在能带上反演平均

限制到严格有序正时间词生成的重构空间。每一单槽板都保持这个空间，把其支撑与其它槽按时间严格隔开，故可直接在这里使用 (3)、(5)。令 $D_L(\psi,f)$ 是宽 $L$ 的板，单槽测试为 $\psi(\tau)f(x)$，$\psi$ 光滑紧支在 $(0,L)$。流分量乘入[时间 Wick 因子](reconstruction.md#公理与-wick-旋转)，即法向乘 $-\mathrm i$、空间分量乘 $-1$。这使得实时间窗反序、空间测试取共轭对应伴随。一般 $\psi$ 的有界性与连续性由前两节的证明同样得到，常数允许依赖支撑及 $C^1$ 范数。板对接给
$$
 D_L(\psi(\cdot-s),f)e^{-sH}=e^{-sH}D_L(\psi,f),\qquad
 D_{L+s}(\psi,f)=D_L(\psi,f)e^{-sH}
$$
于 $s\ge0$ 且第一式位移仍内置时成立。

两侧压在 $P_\Lambda$ 上，记 $H_\Lambda$ 为限制的有界算子。第一式表明对应的算子分布 $T(t)$ 满足 $T'=-H_\Lambda T+T H_\Lambda$。故 $e^{tH_\Lambda}T(t)e^{(L-t)H_\Lambda}$ 的分布导数为零，得到
$$
 P_\Lambda D_L(\psi,f)P_\Lambda
     =\int_0^L\psi(t)e^{-tH_\Lambda}A_\Lambda(f)
                                  e^{-(L-t)H_\Lambda}\,dt .             \tag{6}
$$
可用范数收敛的算子幂级数与紧支测试相乘来解释上述分布求导。常量算子唯一，第二式使其与 $L$ 无关，按谱投影嵌套在不同 $\Lambda$ 上相容，对实 $f$ 自伴。

令 $L=4h$，取 $u_h$ 的时间轮廓。去掉两侧 $e^{-2hH_\Lambda}$ 后，右边是 $A_\Lambda(f)$ 的 $e^{-shH_\Lambda}$ 共轭平均，权 $\rho(s)ds$。与原算子的差至多为 $(e^{2h\Lambda}-1)\|A_\Lambda(f)\|$。取 $h\Lambda\le1/8$，即可吸收。对流取 $h=(8\Lambda)^{-1}$，对磁取 $h=(8(1+\Lambda))^{-1}$，由 (3)、(5) 得 (1)。下一步见[实时间能量域和强局域性](strong.md)。
