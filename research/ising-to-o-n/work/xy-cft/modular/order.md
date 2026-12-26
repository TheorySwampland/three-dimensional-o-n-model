# 固定原始能带上的正序二分

**研究推导，待复核。** 对[矩形的两份部分和](partial.md)作第二次估计。第一次所得次线性余项足以建立[逐时刻联合完全正逼近](jointflow.md)，从而可在本页把能量上界的主系数改成一，并把两个下界的损失都限于真实的压强余项。此处的正序先在压缩上取得，真正局部的正算子见[正谱截取](clip.md)。

## 结论

仍取自由 $\beta_\chi$ 的三维最近邻零场 XY，格距 $1/R$，原格能量 $H$，物理能量 $H_R=R H$，投影 $P_l=\mathbf1_{\{H\le l\}}$。固定开坐标矩形 $\bar U\subset W$ 及 $\alpha\ge0$，记
$$
       p_R=1+\sup_{m=2^j,\ 4\le m\le R}
            (m/R)^\alpha\big(\log Z(m,m,m)-\mathsf p m^3\big)
$$
其中 $\mathsf p$ 为体压强，$Z$ 为周期立方图配分。按[柱曲率的幂次](../action/direct.md#几何与参数)，$1\le p_R\le C R^{1-\delta_0}$。不另加有界压强假设。

存在 $0<\lambda,\ 0<\sigma<1$ 及真实有界自伴算子 $B,C$，分别支在 $W,U^c$，满足 $\|B\|+\|C\|\le e^{C_0R^\sigma}$ 和
$$
 \boxed{\begin{gathered}
          \|P_\lambda(B+C-H_R)P_\lambda\|\le e^{-R^\sigma},\\
   -C_1p_R P_\lambda\ \le\ P_\lambda T P_\lambda
             \ \le\ P_\lambda(H_R+C_1p_R)P_\lambda
                         \qquad(T=B,C).
 \end{gathered}}                                                     \tag{1}
$$
特别在固定原始能带上，二者都可以下平移同阶常数作中心化，也可以上平移同阶常数使压缩非负。与[正能量的次线性单位](../energy/price.md)不同的量词是，此处在固定原始能带取得小于任意负幂的加法误差，暂不要求原算子全谱非负。

## 上半盘的边界导数

取前引[单投影导数](fejer.md)的 $P=P_\lambda,\ G=\gamma R h_*(H)$。取
$\mu<\sigma<\sigma''<\nu<1$
使[第一份二分](partial.md)及其[真实局部演化](flow.md)先用 $\sigma''$ 和同一个更高阶的时间正则性指数 $\nu$。参数可在固定有限组矩形上共同选择，尤其可先在 $U,W$ 间选几份中间矩形。令 $Z$ 为内外及任意辅助上的联合收缩，记
$$
      F_Z(z)=P\sum_i Y_i e^{izG}X_i P,\qquad
      D_Z=-i F'_Z(0),
             \qquad Z=\sum_i X_i Y_i
$$
按[正规延拓](toeplitz.md#结论)读取，辅助指标在线性放大中带入。缩小 $\lambda$ 及实时间长度后，由[逐时刻酉共轭](jointflow.md#先取乘积)，
$$
              \|F_Z(t)\|\le 1+C e^{-cR^{\sigma''}}                 \tag{2}
$$
在固定小实段成立。右端的外乘低能酉不改变范数。

在上半平面 $z=t+iu,\ 0<u\le1$，有
$$
                        \|F_Z(z)\|\le e^{C p_R u^{-(2+\alpha)}} .
$$
这是[联合正曲线的一次热化](../energy/moving.md)的同一估计，在当前原始带也成立。具体地，中间指数减去最高能常值的指数后，可写成 $D_z e^{-c u R H}$，其中 $\|D_z\|\le2$，因为 $h_*(h)/h$ 在未取常值的能量段上有正下界。由[整个远端的直接核分解](../action/direct.md#任意两层矩形)，
$X\mapsto e^{-c u R H} X e^{-c u R H}$
的核范数至多 $e^{C p_R u^{-(2+\alpha)}}$。按[只热化一次](../energy/positive.md#只热化一次)的纯化，$\sum_i Y_i D_z e^{-c u R H}X_i$ 在联合完全有界范数下至多付这一量级。被减去的常值项费用至多一。该步甚至无须两端限带。

用[端点乘子](../energy/warm.md#压住实轴两端)，即在一个底边落在 (2) 内的窄上半菱形乘
$\exp[-p_R(b^2-z^2)^{-q}]$，
$q>2+\alpha$ 为固定整数，$b$ 为半底宽。斜边上 $\operatorname{Re}(b^2-z^2)^{-q}\gtrsim u^{-q}$，故在固定更小上半盘有 $e^{C p_R}$ 上界。再用该半盘圆弧的调和测度及 (2)，得
$$
        \|F_Z(iu)\|\le(1+C e^{-cR^{\sigma''}})\,e^{C p_R u}
                  \qquad (0\le u\le u_0) .                          \tag{3}
$$
$u_0>0$ 固定。全程先对矩阵元再取范数。

令 $u=e^{-10R^\sigma}$。按[次指数核展开 (3)](toeplitz.md#次指数的幂次)，$\|F_Z''(iv)\|\le C R^2 e^{C R^\mu}$ 对 $0\le v\le u$ 成立，只需将中间有界乘子分成常值和有固定谱支撑的两部分。将 $F_Z(iu)$ 展至一次，平方后代入 (3) 再除以 $2u$，得到 $P$ 内任意向量 $\xi$ 上的下界
$$
   \operatorname{Re}\langle F_Z(0)\xi,D_Z\xi\rangle
      \ge -C p_R\|\xi\|^2
         - e^{10 R^\sigma}(\|\xi\|^2-\|F_Z(0)\xi\|^2).              \tag{4}
$$

## 正负向量的联合投影

采用[加权二分证明](partial.md#加权的对偶估计)的 $D_1,D_2,D=D_1+D_2$ 和边缘误差 $s$，先归一化 $\sum_i\|D_i\|_1=1$。将能量权换成 $J=G+C_2p_R$，$C_2$ 充分大。设
$T=\|J^{1/2}D J^{1/2}\|_1$。
仍以 $\eta=e^{-10R^\sigma}$ 构造 $\Psi,\Xi_i,\Theta=\Xi_1+\Xi_2$，故
$$
       \|J^{1/2}\Psi\|^2+\|J^{1/2}\Theta\|^2
                                      \le 2T+C R\eta .
$$
用[两向量消去 (5)](partial.md#两个不同的消去向量)的同一联合投影 $\Pi$。若 $s\le e^{-C_3R^\sigma}$，$C_3$ 取充分大，则
$$
 \begin{gathered}
          \|(1-\Pi)\Psi\|+\|\Pi\Theta\|\le e^{-100 R^\sigma},\\
      \operatorname{Tr}D_1 G
        =\langle\Theta,D_\Pi\Psi\rangle+O(e^{-50 R^\sigma}),\qquad
      \operatorname{Tr}D G=\langle\Theta,G\Psi\rangle .              \tag{5}
 \end{gathered}
$$
这里的反次序导数误差为 $e^{-cR^\nu}$，取相同的 $\sigma<\nu$ 即可。

现在只把 (4) 用于一枚联合酉
$$
                  Z=2\Pi-1,\qquad \xi=\Psi\pm\Theta .
$$
$F_Z(0)\xi$ 分别与 $\Psi\mp\Theta$ 相差至多 $4e^{-100R^\sigma}$，而两者范数平方之差亦为指数小，因为 $Z$ 酉，$P$ 投影只删去了指数小的分量。记 $D_Z=2D_\Pi-GP$。由[反次序的导数 (6)](fejer.md#两侧能量的几何平均)，
$$
          D_Z+D_Z^*=G P Z P+ P Z P G+O(e^{-cR^\nu}).
$$
故 (4) 左边为
$$
     \langle\Psi,G\Psi\rangle+\langle\Theta,G\Theta\rangle
               \mp 2\operatorname{Re}\langle\Theta,D_Z\Psi\rangle
                                 +O(e^{-30 R^\sigma}).
$$
确实，$D_Z+D_Z^*$ 的交叉项在 $\Theta,\Psi$ 间由两端符号相反而相消。各替换中只需 $\|D_Z\|\le e^{C R^\mu}$；$\Psi,\Theta$ 由一阶能量界至多为多项式大小。因此只要 $C_2$ 足够大，
$$
     |2\operatorname{Tr}D_1G-\operatorname{Tr}D G|
       \le \tfrac12(\|J^{1/2}\Psi\|^2+\|J^{1/2}\Theta\|^2)
                                   +O(e^{-20R^\sigma})
       \le T+e^{-5R^\sigma}.
$$
当 $s>e^{-C_3R^\sigma}$，在末尾加 $e^{C_4R^\sigma}s$ 即平凡成立。系数一来自两端的同一个酉检验。

## 取半个对称区间

恢复齐次形式，
$$
 \left|\operatorname{Tr} D_1 G-\tfrac12\operatorname{Tr} D G\right|
 \le \tfrac12\|J^{1/2}D J^{1/2}\|_1
       +e^{-4R^\sigma}(\|D_1\|_1+\|D_2\|_1)+e^{C_4R^\sigma}s .
$$
按[同时分离](partial.md#同时分离)，此处公共算子的区间正是
$$
        -C_2p_R P/2\ \le\ Z_0\ \le\ P(G+C_2p_R/2)P .
$$
该区间的中心为 $P G P/2$，半宽为 $PJP/2$。故所求两局部算子的压缩分别接近 $Z_0$ 和 $PGP-Z_0$，误差至多 $e^{-4R^\sigma}$。在 $P$ 内 $G=\gamma H_R$，除以 $\gamma$ 即得 (1)。
