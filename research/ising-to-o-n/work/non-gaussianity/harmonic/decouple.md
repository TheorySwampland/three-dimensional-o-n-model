# 弱外腿与内场磁根的整函数分离

**研究推导，待复核。** 从[单弱腿的壳窗消去](outside.md#结论)得到任意多枚同号弱腿的整函数结论。两窗的同号配对表完整保留，允许某一级荷矩很小。误差先按一次磁配对的幂作单位。这里利用同号空块的行列式，在主磁配分的根上也比较整个函数。

## 结论

沿用[外壳窗](halo.md#归一化)与[弱单腿](outside.md#结论)的三维最近邻零场、固定有限 $N\ge3$、端点选态、W、内尺度 $r$ 的宽二荷纪录、内核的向外正则半径与常数外行 $W$。在这两页的单位下，置
$$
      \sigma=\mathscr E_r^{1/4},\qquad
      X=-\mathrm i\zeta_W,\qquad
      V=-\mathrm i(\zeta_x+\bar\zeta_y)
                       +\sum_{j=3}^N (s^j)_{u_j}/\sqrt{g_r}.
$$
内列 $x,y,u_j$ 支在 $Q_{C_0r}$，每格模至多 $C_0/r^3$。允许逐格复色，$\bar\zeta_y$ 只对自旋取共轭。定义
$$
   \phi(s,V)=\pi\!\left[e^{s V/\sigma-s^2\pi V^2/(2\sigma^2)}\right],
          \qquad
   Z_y(t)=\pi[e^{t\zeta_W+\bar\zeta_y}].
$$
对每个 $R<\infty$，在 $|s|,|t|\le R$ 及所列各窗上一致有
$$
 \boxed{\quad
   \pi\!\left[e^{s V/\sigma+t\sigma X-s^2\pi V^2/(2\sigma^2)}\right]
                       =\phi(s,V) Z_y(-st)+o(1).
        \quad}                                                       \tag{1}
$$
特别对于任意固定整数 $m\ge1$，
$$
 \boxed{\quad
    \pi\!\left[(\sigma X)^m e^{s V/\sigma-s^2\pi V^2/(2\sigma^2)}\right]
       =(-s)^m\frac{\pi[\zeta_W^m\bar\zeta_y^m]}{m!}
                            \phi(s,V)+o(1).
        \quad}                                                       \tag{2}
$$
允许固定次 $s$ 导数及对所有内色作固定次方向导数。有限多不同的同号弱腿用非负和极化，非负和按其常数行重新定标即可。

用[同号幂的回归](../duplicate/anchor.md#结论)时，可在其允许的几何和窗类中进一步识别 $Z_y$ 的极限。这里没有把 (2) 的误差除以可能趋零的 $\pi[\zeta_W^m\bar\zeta_y^m]$。

## 行列式的交叉块

先取 $x,y,u_j$ 实且满足逐点的闭未来条件
$$
              x+y\ge\sqrt{(x-y)^2+\sum_j u_j^2}.
$$
对 $s,t$ 两个方向用[同号弱外腿的两变量行列式](../forecast/double.md#小复盘中的外腿矩)。对未扣二次的表，在稳定逼近中有
$$
   P(s,t)=\det
       \begin{pmatrix} I+sB & tD\\
                        s D^\top&I+t C\end{pmatrix}
$$
其中 $B,C$ 实对称，已把 $\sigma,\sigma^{-1}$ 吸收。$P(0,t)$ 趋于一，故 $\operatorname{tr}C\to0$、$\|C\|_{\rm HS}\to0$。在每个固定格距先取这个逼近极限。下述估计中可将 $C$ 置零；确切地，若 $I+sB$ 的逆有界，消块后 $\det(I+tC-stD^\top(I+s B)^{-1}D)$ 与去掉 $tC$ 的行列式相差趋零。这由其余矩阵迹范数有界以及 $\det_2$ 在二阶 Schatten 范数上的连续性得到。也可在 $t=0$ 比较各阶迹，对有界 $t$ 用 $\left|\det(I+H)\right|\le\exp(\Re\operatorname{tr} H+\|H\|_{\rm HS}^2/2)$ 后取紧集极限。

由零处系数，
$$
 \begin{aligned}
       \operatorname{tr} B^4&= -\kappa_4(V)/(6\sigma^4)+o_{\rm app}(1)
                                                       \lesssim1,\\
       \|D\|_{\rm HS}^2 &= -\pi(X V)+o_{\rm app}(1)
                                   =K(W,y)+o_{\rm app}(1)\lesssim1,\\
       \|B D\|_{\rm HS}^2
           &=-\kappa(X,V,V,V)/(6\sigma^2)+o_{\rm app}(1)=o(1).
 \end{aligned}                                                       \tag{3}
$$
$o_{\rm app}$ 仅指逼近。最后一行只须比较 $\log P$ 的 $s^3 t$ 项。$V$ 有任意多横色也成立，因为四阶任意真实颜色只用固定三个[两对四阶型](../summable/average.md#两对变量的正性)的线性组合，每项有[单弱腿消失 (1)](outside.md#结论)。首行只需固定内盒的非负包络，$D$ 型至多 $C_{C_0}\mathscr E_r$。

## 保留角荷矩而去掉内块

删去 $C$ 后，$[s^m t^m]P$ 等于 $\det(I-st D^\top D)$ 的相应系数。事实上 Schur 补中每次 $t$ 均伴随至少一次 $s$，而 $I+sB$ 的逆在零处为一。固定格距在原指数中按总荷计算，$m$ 枚 $X$ 只允许 $V$ 留出 $m$ 枚 $\bar\zeta_y$。所以
$$
                  \det(I-st D^\top D)\ \longrightarrow\ Z_y(-st).
$$
收敛在复紧集一致，由 $\|D\|_{\rm HS}^2\lesssim1$ 得到。没有对 $\operatorname{tr}B^2$ 要求一致界。

给定 $R$，在 $[R+1,R+2]$ 选一条以该数为半径的圆，使 $\|(I+sB)^{-1}\|\le C_R$ 在圆上成立。确实 $|b|\ge1/(2R+4)$ 的 $B$ 特征值个数由 (3) 有统一上界，删去其根模附近充分短的区间即可。在圆上
$$
   \|D^\top(I+sB)^{-1}D-D^\top D\|_{\rm tr}
                \le C_R\|D\|_{\rm HS}\|BD\|_{\rm HS}=o(1).
$$
左边用迹范数。故 Schur 补的行列式与 $Z_y(-st)$ 相差 $o(1)$。另一因子 $\det(I+sB)$ 乘上内场的二次修正后在圆上一致有界，由[纯窗整函数估计](entire.md#整个函数的一致阶)及固定格距的紧集收敛得到。对整函数的差作最大模估计，给出 (1)。这也解释了为何不需要在某个固定圆上假定内场的配分有正底。

对一般复色列，只须在一份固定正的时间窗附近沿实向量方向扰动，保持在刚才的实闭锥。对 $s$ 先取任意阶系数，在每个固定的更大半径 $R_1$ 上有统一界和 $o(1)$ 的误差。由 $s$ 的第 $k$ 阶系数关于内窗为 $k$ 次齐次式，从实锥插值到所列复窗至多多付 $C_{C_0}^k$。先取 $R_1>2 C_{C_0}R$ 再求和即得 (1)。所有固定次导数用 Cauchy。

## 同一有号报告中也成立

对[有号报告](weakpost.md#记号与结论)取固定精度界及协方差正底，在 (2) 左端将 $V$ 按报告校正，扣掉相应参考均值及方差，$X$ 原样保留。则对任意预选的固定批方向、固定 $m$，(2) 右端可以保持原样，误差依参考记录律趋零，仍有复紧集上的联合结论。

说明尺度更换。用[同号任意固定阶的报告转移 (2)](../forecast/double.md#结论)，可直接将该文的 $\eta$ 换成 $\sigma$，这里 $\eta\lesssim_{C_0}\sigma\to0$。若先按 $\eta$ 转移，误差会乘可能无界的 $(\sigma/\eta)^m$。具体地，外腿的两变量行列式仍用 (3) 前两行。单外腿的[小集合放大](weak.md#放大任一小集合)中，$\#B/n\lesssim\sigma$ 时 $L_B\lesssim\sigma^\epsilon$，所以可用 $1+\sigma^{-\alpha}\mathbf1_B$ 作包络，原来按 $\eta^4$ 计的 $d$ 仍有界。因而[单腿估计 (2)](weak.md#设定及结论)及其取系数证明可用 $\sigma$ 及 $J'=\log(1/\sigma)$，内场复域只缩小或差固定倍数。赋予内腿的原始 Wick 界中 $(C(k+1)J)^{C(k+1)}\eta^{k+a}$ 在 $J=\log(1/\eta)$ 大时随 $J$ 不增，故可换成相应的 $J',\sigma$ 并调整 $C$。其余同号居中及固定步报告所用的低阶误差条件均为这份尺度的上界。由此可直接在 (2) 的单位应用报告定理。
