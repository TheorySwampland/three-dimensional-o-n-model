# 任意带号格胞预测与精确格胞和的条件高斯逼近

研究推导，待复核。三维最近邻铁磁单位球面，固定 $N\ge3$，$\beta\in\mathcal D_N$，$m_*=0$。用[过面分区](separator.md)的零场偶周期极限、两窗 $w_\pm$、$w=w_++w_-$ 及分隔面 $P$。记
$$
   X_R=\sum_{x\in Q_R}G(x),\qquad u=X_R/R,\qquad
   \alpha=\sqrt{X_R/R^3},\qquad
   d=\lfloor R^{0.9998}\rfloor,\quad l=\lfloor R^{0.98}\rfloor .
$$
以下取任意充分大且 $u\le R^{1/50000}$ 的半径。按固定格网分成边长 $l$ 的格胞，取与 $P+Q_d$ 相交的全部格胞，或其中任意一些，记为 $C_1,\ldots,C_m$。令
$$
        b_0=w,\qquad b_j=\mathbf1_{C_j}/\sqrt{l^3 X_l}
                       \quad(1\le j\le m),\qquad
        \mathcal B=\operatorname{span}_{\mathbb R}\{b_1,\ldots,b_m\}.
$$
三个内轴为 $X,Y,Z$，其余 $N-3$ 根轴在**全格**的记录记为 $U$，允许它为空。以 $V=(U,X)$ 为全格记录，置
$$
      K(i,j)=\mathbb E[Y_iY_j\mid V],\qquad
         K_0(i,j)=\mathbb E K(i,j)=G(i-j)/N .
$$
这里 $K$ 是[过面分区](separator.md)中的复核除以二。

## 结论

* 至少九成的 $V$ 上，同时有
$$
 \boxed{\begin{aligned}
   \sup_{f\in\mathcal B\setminus\{0\}}
           \frac{|K(w,f)|^2}{K(f,f)}
                           &\le C u^2 R^{-1/5000},\\
   \sup_{f\ge0,\,\operatorname{supp}f\subseteq P,\, f\ne0}
           \frac{|K(w,f)|^2}{K(f,f)}
                           &\ge c u^{-3}.
 \end{aligned}}                                                     \tag{1}
$$
第一行的格胞系数允许带号，可逐张振幅选择。第二行只用一层上的读数，允许逐点选系数。因 $u^5 R^{-1/5000}\to0$，两种预测方差相差严格幂次。
* 取 $A_{ij}=K_0(b_i,b_j)$，指标从零至 $m$。按全变差距离，
$$
 \boxed{\qquad
   \big\|\mathcal L(U,(X_{b_j})_{j=0}^m)
        -\mathcal L(U)\otimes\mathcal N(0,A)\big\|_{\rm TV}
                                \le C R^{-0.015} .
        \qquad}                                                     \tag{2}
$$
特别地，允许在 $U$ 及所有精确的 $X$ 格胞和上作任意非线性预测，
$$
 \boxed{\qquad
      \mathbb E\,\mathbb E[X_w\mid U,(X_{b_j})_{j=1}^m]^2
                        \le C u^2 R^{-1/5000}.
        \qquad}                                                     \tag{3}
$$
只用 $N-3$ 根整格记录是为了给 $X$ 以外再留两个空轴。式 (3) 没有给定整张 $V$。式 (2) 也可同时对任意 $1\le k\le N-2$ 根被测轴作出，$U$ 改为未使用的 $N-2-k$ 根轴，右边取 $k$ 份独立的同协方差高斯。

## 确定性格点谱与面带

用概率 Haar 测度。这里需要对所有 $a\ge1$ 的谱下界
$$
             \widehat K_0(p)\gtrsim
                \frac{X_a}{1+a^2 |p|_\infty^2}
                       \quad\text{几乎处处}.                        \tag{4}
$$
说明怎样直接在当前温度使用[线性过去的延拓](../../../ising-to-o-n/work/non-gaussianity/contact/linear.md#一个时间延拓)中的这一步。零场红外界和无磁化给谱的绝对连续性。对第一坐标取时间，由[联合谱锥 (1)](../erosion/cone.md#转移能量和格点动量的显式下界)，横频 $q\ne0$ 处的转移能量 $E\gtrsim |q|_\infty$，故关于时间频率 $t$ 是
$$
      \frac{1-e^{-2E}}{(1-e^{-E})^2+2 e^{-E}(1-\cos t)}
$$
的正混合。具体可将联合谱按横频分解，逐时间取 Fourier 系数，该式与实际的时间边缘矩相同。其它两轴也成立。于是每一坐标随绝对值增加时密度不增，且当另外两坐标的最大模为 $s$，把这一个坐标的绝对值从零变到 $s$ 最多损失固定倍。从 $0<t<t'\le\pi$ 增大时，至多损失 $C(t'/t)^2$ 倍。

可在开八分体内用连续代表。确实在每个内紧盒，逐轴比值界给几乎所有线段上 $\log\widehat K_0$ 的一致 Lipschitz 界，逐坐标相连给几乎处处点对的界，可取连续延拓。密度的严格正底也可在有限实表上先给定偶子格，奇点条件独立且单点条件方差有正底，再交换奇偶。于是 $|p|_\infty=s$ 时谱密度与 $\widehat K_0(s,s,s)$ 一致可比，只须保持一根最大坐标，依次增大其余两根。对角线上从 $s$ 到 $s'>s$ 先只增大第一根，另外两根再跟上，总共至多损失 $C(s'/s)^2$ 倍。

写 $F_a=\widehat K_0(1/a,1/a,1/a)$。上面的比较已给出 (4) 中把 $X_a$ 换成 $F_a$ 的式子。反向估 $X_a$，把 $\mathbf1_{Q_{2a}}$ 的方差除以盒体积，所得至少为 $c X_a$。在 $s\ge1/a$ 处用 $C F_a$ 和 Parseval，在 $s<1/a$ 处用 $C F_a/(a s)^2$ 并把归一后的窗频率权上界为 $C a^3$，合计至多 $C F_a$。这证明 (4)，不需要高温侧逼近。

若 $f$ 支在 $P+Q_{2d}$ 上，则
$$
         |K_0(w,f)|^2\lesssim
           K_0(f,f)\,\frac{\alpha^2 R^2 d}{X_d}
                    \lesssim K_0(f,f)\, u^2 d/R .                  \tag{5}
$$
在此带及再加宽 $d$ 的范围，$K_0 w$ 的模至多 $C\alpha$，一步差至多 $C\alpha/R$。第一项用整盒行和，第二项把平移放在窗上，仅移动 $O(R^2)$ 点，且核逐项至多 $C X_R/R^3$，见[轴值比较](interval.md#零场输入与选管径)。乘一个在前一范围为一、后一范围外为零、一步差 $O(1/d)$ 的截断，得表 $v$。在 Fourier 空间用 Cauchy 和 (4)，
$$
  |(v,f)|^2
      \lesssim K_0(f,f)X_d^{-1}
                      (\|v\|_2^2+d^2\|\nabla v\|_2^2)
      \lesssim K_0(f,f) X_d^{-1}\alpha^2 R^2 d .
$$
由[有限管的乘积 (1)](interval.md#结论)，$X_d\gtrsim R/u$，证 (5)。

还需 $A\succeq c I$。在格胞子矩阵上，只用 (4) 取 $a=l$，保留 $|p|_\infty\le\pi/l$。单格胞指示的 Fourier 模在此至少为 $c l^3$，平移相位按边长 $l$ 的格网在此频盒正交。所以任意实格胞系数列 $v_j$ 满足
$$
          K_0\left(\sum_{j\ge1}v_j b_j,\sum_{j\ge1}v_j b_j\right)
                                \ge c\sum_{j\ge1} v_j^2.
$$
另有 $K_0(w,w)\asymp1$，因 $X_{R/8}\gtrsim X_R$ 且窗内有正比例内点。交叉项由 (5) 吸收，证得整个矩阵的下界。

## 同时控制全部系数

记 $A^V_{ij}=K(b_i,b_j)$。由[停场方差 (8)](stopping.md#全部外平面记录的协方差涨落)得
$$
         \left(\mathbb E\|A^V-A\|_{\rm HS}^2\right)^{1/2}
                           \le C R^{-0.019}.                       \tag{6}
$$
事实上 $m\lesssim(R/l)^3\lesssim R^{0.06}$。对两枚格胞腿，用两盒版本在 $l$ 尺度极化，$u_l=X_l/l\lesssim u R^{0.02}$，所以
$$
                 \sqrt{\Delta_l}=l^{-1/10}u_l^{4/5}
                              \lesssim R^{-0.082}u^{4/5}.
$$
对 $w$ 和格胞的混合项，改在 $R$ 尺度极化，格胞腿需乘回的倍率至多为
$$
        \sqrt{R^3 X_R/(l^3 X_l)}\lesssim(R/l)^{5/2}
                                       \lesssim R^{0.05},
$$
由[滑动红外](interval.md#零场输入与选管径)。因此总的均方根至多
$$
 C\sqrt{\log R}\,\big[m\sqrt{\Delta_l}
             +(1+\sqrt m R^{0.05})\sqrt{\Delta_R}\big],
$$
按 $u\le R^{1/50000}$ 得 (6)。

除去概率 $o(1)$ 的表，可用 $\|A^V-A\|_{\rm op}\le R^{-0.01}$。此时 $A^V\succeq c I/2$，所以 (5) 在格胞空间有同一量级的条件版本，即 (1) 首行。对[过面分区 (4)](separator.md#结论)取足够高的固定成功概率，把表 $\mu$ 等比例缩小至总质量 $c/u$。沿用该页的 $U_y^{\rm ang}=2K(y,w)$，取 $h_y=\mu_y/U_y^{\rm ang}$，则
$$
     K(w,h)=c/(2u),\qquad K(h,h)\lesssim u^2\sum_y\mu_y\lesssim u .
$$
故有 (1) 次行。这还说明在 $K$ 内积下从 $h$ 减去对 $\mathcal B$ 的正交投影后，仍能得到 $c' u^{-3}$ 的预测下界，因已减去部分与 $w$ 的配对至多 $C u^{3/2}R^{-1/10000}=o(u^{-1})$。

## 从共同旋转到全变差

先同时测量 $k$ 根轴 $X^1,\ldots,X^k$，保留两根空轴 $Y,Z$。令 $T=(X^a_{b_j})_{a,j}$，$U$ 为其余 $N-2-k$ 根轴的全格记录，$V$ 仍指 $Y,Z$ 以外全部坐标。对只在 $T$ 上光滑的有界测试 $F(U,T)$，一阶导数有界，有
$$
      \mathbb E[T_{ai} F]
        =\mathbb E\sum_j A^V_{ij}\,\partial_{aj} F.                \tag{7}
$$
将 $Y_{b_i} F$ 在 $X^a,Y$ 平面共同旋转，令 $(X^a)'=Y,\ Y'=-X^a$。$U$ 完全不动，导数中的 $Y_{b_i}Y_{b_j}$ 可以给定 $V$ 计算。这一步只用零场旋转不变性，故允许测试依赖整格的 $U$。

令 $\Sigma=I_k\otimes A$，$D=\Sigma^{-1/2}T$，置
$$
           B=\Sigma^{-1/2}(I_k\otimes A^V)\Sigma^{-1/2}-I .
$$
由 (6)，$\mathbb E\|B\|_{\rm HS}\le C R^{-0.019}$。取独立标准高斯向量 $W$，设 $D_t=tD+\sqrt{1-t^2}W$。在 $0\le t<1$，对有界光滑测试 $F(U,D_t)$ 由 (7) 及高斯分部得
$$
      \frac{d}{dt}\mathbb E F(U,D_t)
            =t\,\mathbb E\operatorname{tr}(B\nabla^2 F(U,D_t))
            =\frac{t}{1-t^2}\,
              \mathbb E\left[F(U,D_t)
                         (W^{\mathsf T}B W-\operatorname{tr}B)\right].
$$
给定原自旋后括号的二阶范数为 $\sqrt2\|B\|_{\rm HS}$。取 $\varepsilon=R^{-10}$，积到 $t_*=\sqrt{1-\varepsilon^2}$，测试的上确界范数取一，误差至多 $C R^{-0.019}\log R$。这给出 $(U,\Sigma^{1/2}D_{t_*})$ 与独立高斯目标的全变差界。可先给测试在高斯变量上卷积以消除光滑性要求，两侧在该变量上都有条件密度。

## 去掉末端平滑

在每个格胞中心附近各选一个格点，另在一座远窗中心选一个。所选位置互不邻接，每个只影响一个权表 $b_j$，该处系数记为 $c_j$，满足 $c_j^{-1}\le C\sqrt{R^3 X_R}$。给定所选位置以外的自旋及全部 $U$。这些点条件独立，固定其中一点，设 $r=\sqrt{1-|U_i|^2}$。该点被测的 $k$ 个坐标在半径 $r$ 的实球上有密度。无作用时恰为均匀球密度，因为余下两个坐标为 $Y,Z$。加入邻场后权为
$$
       e^{a\cdot x}
          \int_{S^1} \exp\big(\sqrt{r^2-|x|^2}\,b\cdot\omega\big)\,d\omega,
                         \qquad |a|+|b|\le C .
$$
它及倒数一致有界，内积分关于 $r^2-|x|^2$ 为整函数，在此区间一阶导数有界。所以平移 $v$ 的全变差损失至多 $C|v|/r$，径向缩放 $t_*\in[1/2,1]$ 的损失至多 $C(1-t_*)$。可分别比较重叠处的密度和两球的对称差。未条件化时 $\mathbb E(1/r)\lesssim1$，因单点是球面先验且至少留了三个坐标。

恢复到 $T$ 的坐标，每组读数为已知平移 $a_j'$ 加 $c_j$ 乘所选点的向量，$|a_j'|\lesssim R^3$。再给定 $W$，比较 $T$ 与 $t_*T+\varepsilon\Sigma^{1/2}W$。逐组用上述平移缩放界，独立性给联合全变差至多各组代价之和。撤去条件后总损失至多
$$
       C(m+1)\big[\varepsilon^2+
             \sqrt{R^3X_R}(\varepsilon^2 R^3+\varepsilon)\big],
$$
因为每个对角方差 $A_{jj}$ 有界。此项为 $o(R^{-1})$，故得 (2) 及多轴版本。

## 任意预测

最后取 $k=1$，$H=\mathbb E[X_w\mid U,(X_{b_j})_{j\ge1}]$。由条件 Jensen 和零场 Lee–Yang 次高斯界，$H$ 与 $X_w$ 的四次矩一致有界。以 $[-L,L]$ 截断二者，$L=R^{0.002}$。则 $\mathbb E H^2=\mathbb E H X_w$ 的截断误差至多 $C L^{-2}$。由 (2) 截断后的乘积期望换到高斯律只损失 $C L^2 R^{-0.015}$，$H$ 的截断平方也有相同误差。在高斯律下撤去目标窗截断仍只付 $C L^{-2}$，由高斯尾和预测截断上界即可。此时最佳预测是线性项，其平方范数由 (5) 至多为 $C u^2 d/R$。所以若 $s^2=\mathbb E H^2$，则
$$
        s^2\le C R^{-0.004}
                  + C u\sqrt{d/R}\,(s^2+C R^{-0.004})^{1/2},
$$
即得 (3)。

这些估计仍允许逐点读取的角预测把信号放到格胞内部。尚需利用实际最近邻作用把过面信号和格胞和联系起来，或进一步缩小保留 (2) 的格胞。
