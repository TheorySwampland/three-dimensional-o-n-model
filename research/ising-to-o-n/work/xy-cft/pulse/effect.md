# 整个物理低能带的局部正效果幂界

**研究推导待复核。** 取三维临界自由 XY 的任一伸缩不动磁聚点。在[完整物理共形空间](../fixed/group.md)上写 $\Omega$ 为真空、$\omega$ 为真空态、
$D=D_{\rm p}$ 为径向能量、$E_L=\mathbf1_{\{D\le L\}}$，$M_R$ 为以原点为心、半径 $R$ 的时间零圆盘的物理代数。本文将[固定局域效果的绝对连续性](../copy/effect.md)定量化，同时保留任意物理荷。输入另用[物理有限带的右逆](../copy/frame.md)及[物理径向秩](../copy/purity.md)。不要求不同聚点的磁谱重数相同或物理空间等于磁空间。

## 结论

任取固定 $L<\infty$、$0<R<\infty$，
$$
             0<\alpha<\alpha_R
                 :=1-\frac2\pi\arctan R
                  =\frac2\pi\arctan(1/R) .
$$
有各场一致的
$$
         \boxed{\qquad
           \|E_L A E_L\|\le C_{L,R,\alpha}\,\omega(A)^\alpha ,
                 \qquad A\in M_R,\qquad 0\le A\le1 .
                \qquad}                                           \tag{1}
$$
特别给定任意 $\eta>0$，可取固定 $R>0$ 充分小，在整张低能带上把真空概率的幂只降到 $1-\eta$。圆盘内的测量不需要有经典相位代表。盘和低态也可同时用任一保真空且保持 $D$ 的对称搬动。本文不作 $\alpha=\alpha_R$ 的端点断言。

## 用局域算子制备给定的一串升态

用[盘模读数 (1)、(3)、(5)](../copy/frame.md)的记号
$$
      B=-(2\pi)^{-1}\log\Delta_{M_1},\qquad
      J(X)=e^{-\pi B/2}X\Omega,\qquad P_\pm=B\mp iA_{\rm dil}.
$$
$A_{\rm dil}$ 生成伸缩，$S_u=e^{iuA_{\rm dil}}$ 将空间长度乘 $e^u$。有 $[D,P_\pm]=\pm P_\pm$、
$\|P_-E_h\|\le h,\ \|P_+E_h\|\le h+1$。对任意 $s>0$，定义有限带上的读数
$$
           W_s v=e^{-sD}e^{P_+}v .
$$
指数按升态级数在热步后求和。任取整数 $N>L+1$、$v\in E_L\mathcal K,\ \|v\|\le1$ 和充分小的 $r>0$，有 $X_r\in M_r$ 使
$$
    \boxed{\qquad
       \|X_r\|\le C_{N,L},\qquad
       \|r^{-L}e^{-sD}X_r\Omega-W_s v\|
                          \le C_{N,L,s}r^{N-L} .
       \qquad}                                                    \tag{2}
$$
$X_r$ 可以先选后定 $s$，只须 $r$ 对 $s$ 足够小。

说明热步如何允许把盘模幂移到边界。对 $0\le y<\pi/2$ 和有限带向量，有
$$
       e^{yB}=
        e^{\tan(y/2)P_+}\,
           (\cos(y/2))^{-2D}\,e^{\tan(y/2)P_-} .                   \tag{3}
$$
式子先在原点作幂级数，按[三维李代数的分解](../copy/frame.md#伸缩和盘模的解析宽度)或逐项求导得到。左边在 $0\le y<\pi/2$ 由同页 (3) 的指数矩解析，右边在此区间由升算子幂的界局部解析，因而相等。将 (3) 先作用在 $E_h$、再在左面加 $e^{-sD}$。最右项范数至多 $e^h$，且只降能；中项至多 $2^h$。升态项加热步后范数至多
$$
         \sum_{k=0}^\infty e^{-sk}
              \frac{(h+1)\cdots(h+k)}{k!}=(1-e^{-s})^{-h-1}.
$$
故加热后的右端有范数界 $C_s^{h+1}$，并且按算子范数连续到 $y=\pi/2$。边界值为
$$
                         e^{-sD}e^{P_+}2^D e^{P_-}.
$$
这里没有假定任意有限能态本身在 $e^{\pi B/2}$ 的定义域内。

令 $f=e^{-P_-}2^{-D}v$，它仍在 $E_L$ 内，范数至多 $e^L$。按[单位盘有限带满射](../copy/frame.md#结论)，可选 $X\in M_1$ 使
$$
              E_N J(X)=r^{L-D} f,\qquad \|X\|\le C_{N,L},
$$
因 $r^{L-D}$ 在 $E_L$ 上是收缩。令 $X_r=S_{\log r}XS_{-\log r}$。由[缩盘 (5)](../copy/frame.md#较小的盘)得
$$
              J(X_r)=r^D J(X),\qquad E_NJ(X_r)=r^L f .
$$
在 $e^{-sD}e^{yB}J(X_r)$ 上，带外部分 $(N+j,N+j+1]$ 的范数上盖为
$C_s^{N+j+2} r^{N+j}\|X\|$，可一致求和。对 $y<\pi/2$ 先截有限带应用 (3) 时，可先不加热，用 $\tan(y/2)<1$ 得依赖 $y$ 的指数上界，在 $y$ 充分小时直接取极限。随后按解析性延至全部 $0<y<\pi/2$。具体地，左端因 $J(X_r)=e^{-\pi B/2}X_r\Omega$ 在该条带全纯，右端各带之和对 $r$ 充分小在整条实段邻域局部全纯，因 $|\tan(y/2)|<e^{s/2}$ 且 $|\cos(y/2)|$ 仍离零即可。故带外上盖也可用于整个实段。令 $y\uparrow\pi/2$ 时左侧由谱支配趋于 $e^{-sD}X_r\Omega$。主项按边界值变成
$r^L e^{-sD}e^{P_+}2^D e^{P_-}f=r^L W_s v$。对带外求和得到 (2)。

## 对跖点的实时间空档

设 $A$ 如 (1)，记 $a=\omega(A)$、$F=I_{\rm p}\sqrt A I_{\rm p}$。由[物理平面反演 (1)](../fixed/inversion.md#结论)及 $I_{\rm p}D I_{\rm p}=D$，只须估计 $\|F E_L\|$。$F$ 支在半径 $1/R$ 的盘外，$\|F\Omega\|=\sqrt a$。对任意
$$
                   0<b<b_*:=2\arctan(1/R)
$$
及充分小的 $r$，有
$$
            [F,e^{itD}X_r e^{-itD}]=0\qquad(|t|\le b).
                                                                    \tag{4}
$$
确实物理径向时间在普通时空原点的轨道是 $(\tan(t/2),0)$，见[完整物理网的几何作用](../fixed/group.md#表示与局部几何)。该时间段紧含于同一正则图，充分小的盘的整个轨道留在半径 $1/R$ 的双锥内。由盘对偶，(4) 成立。这里用的是实时间在同一图内的局部性，没有将任意物理荷的时间演化认作周期群。

任取单位向量 $\psi$，函数
$$
                       f_r(z)=\langle\psi,F e^{izD}X_r\Omega\rangle
$$
在上半平面全纯，模至多 $C_{N,L}$。由 (4)，它在实区间 $[-b,b]$ 上的模至多 $C_{N,L}\sqrt a$。固定 $0<b'<b$ 和 $0<\epsilon<1$，取 $s>0$ 足够小，使从 $t+is$ 看 $[-b,b]$ 的上半平面调和测度在 $|t|\le b'$ 时均至少为 $1-\epsilon$。两常数估计给
$$
                   |f_r(t+is)|\le C_{N,L} a^{(1-\epsilon)/2}
                                  \qquad(|t|\le b').
$$
代回 (2)，令 $r=a^\xi$，先取 $\xi>0$ 使 $\xi L\le\epsilon/2$，再取 $N$ 使 $\xi(N-L)>1/2$，即得
$$
               |\langle\psi,F e^{itD}W_s v\rangle|
                   \le C a^{(1-2\epsilon)/2}
                            \qquad(|t|\le b').                     \tag{5}
$$
$a$ 离零的范围可增大常数；$a=0$ 可在整段论证用任意正上盖再送零。各参数只依赖 $R,L,b,b',\epsilon$。

## 从一串升态回到原向量

先设 $D v=dv$、$d\le L$。单位圆盘函数
$$
          G(w)=\sum_{j=0}^\infty
                   \frac{e^{-s(d+j)} w^j}{j!}
                         \langle\psi,F P_+^j v\rangle
$$
在闭盘上有统一上界，因升态范数的阶乘估计。其边值恰为
$e^{-itd}\langle\psi,F e^{itD}W_s v\rangle$，因为只出现 $d+j$。在弧 $|t|\le b'$ 上用 (5)，其余用常数，圆盘中心的次调和估计给
$$
                |\langle\psi,Fv\rangle|
                        \le C a^{(1-2\epsilon)b'/(2\pi)} .
$$
取 $b',b$ 逼近 $b_*$、$\epsilon$ 充分小即可使平方后的幂大于指定的 $\alpha$。最后在 $E_L$ 的正交本征基上求和，按[共同秩上界 (1)](../copy/purity.md#结论)只付依赖 $L$ 的常数，证明 (1)。

## 注记

真实局部支撑的用处在 (4)。若投影由某一小孔和远至整张余面的控制变量共同决定，不能只用孔径作为 (1) 的 $R$。例如两个孔相距很远，按两孔余面控制时，投影支撑可大到漏掉另一只孔的整面。在此情形先把其中一孔固定，可对另一孔的缩小使用本结论；同时缩两孔须另作估计。
