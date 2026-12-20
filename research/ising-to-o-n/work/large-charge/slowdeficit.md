# 三维临界 XY 同窗四阶亏损的衰减速度

三维零场最近邻铁磁 XY 取 $\beta_\chi$，均用无限体积自由态，$Q_R=[-R,R]^3\cap\mathbb Z^3$。写 $z_x=e^{i\theta_x}$，$G(x)=\langle z_0\bar z_x\rangle$，$g(n)=G(ne_1)$，
$$
 X_R=\sum_{x\in Q_R}G(x),\quad a_R=X_R/R^3,\quad
 D_R=R^3a_R^2,\quad A_R=\max_{1\le r\le R}\sqrt{D_r},\quad
 s=3-\limsup_{R\to\infty}\frac{\log X_R}{\log R}.
$$
$G$ 是点积二点函数，$D_R$ 是与平方泡图对比的尺度量。令
$$
 S_R=\left\langle\left|\sum_{x\in Q_R}z_x\right|^2\right\rangle,\qquad
 f=S_R^{-1/2}1_{Q_R},\quad M=\sum f_x z_x,\qquad
 d_R=1-\tfrac12\langle |M|^4\rangle .
$$
旋转对称给 $-\kappa_4(\Re M)=3d_R/4$，而 $\langle(\Re M)^2\rangle=1/2$。以下给出直接作用于这个四阶亏损的估计，无需假定荷二关联下界。

## 结论

对全部 $R\ge2$ 有尺度一致的 $c,C>0$ 使
$$
 \boxed{\displaystyle d_R\ge c A_R^{-32}\exp(-C\sqrt{\log(2R)}) .}            \tag{1}
$$
特别地，若 $s=3/2$，则 $\log d_R/\log R\to0$。此时在任意无穷半径列上都排除了按固定负幂衰减。若 $X_R\lesssim R^{3/2}$，则 (1) 中可略去 $A_R$ 因子。

若 $1<p<3/2$ 且某半径 $R$ 满足
$$
 X_j/X_R\le C_0(j/R)^{3-p}\quad (1\le j\le R),
$$
则有只依赖 $C_0,p$ 及模型的 $c,b>0$ 使
$$
 \boxed{\displaystyle d_R\log^b(e/d_R)\ge c D_R^{-2/(2-p)} .}               \tag{2}
$$
由[反射尺度估计](../os/reflection.md)，$1\le s\le3/2$。若 $s<3/2$，可取任意 $s<p<3/2$，沿 $X_R/R^{3-p}$ 的无穷多个纪录应用 (2)。所以全部情形统一得到
$$
 \boxed{\displaystyle
 \liminf_{R\to\infty}\frac{-\log d_R}{\log R}
 \le \min\left\{s,\frac{2(3-2s)}{2-s}\right\}.}                            \tag{3}
$$
这里第一项来自[三条同窗腿下界](../dimer-hit/rigidity.md#三条同窗腿的增强)的 $d_R\gtrsim a_R$。第二项在 $s>3-\sqrt3$ 时严格改善它。

## 对停止面的半径作平均

置 $a=a_R,A=A_R$，记
$$
 H_{uv}(y)=\langle z_u z_v \bar z_y^2\rangle,\qquad
 H_f(y)=\sum_{u,v}f_u f_v H_{uv}(y),\qquad Z_f=\sum_{y\in Q_{2R}}H_f(y).
$$
以下用[首次停止](foldcharge.md)的有限图构造。对停止面半径取平均后，每个可能的停止点只付一维的深度和。

取两子盒 $U,V\subset Q_R$，各有至少 $c R^3$ 个点，任意 $u\in U,v\in V$ 都有 $R\le |u-v|_\infty\le 2R$。令 $m=g(6R)$，则 $G(u-v)\ge m$。由[位置比较与粗倍增](../infrared/scale.md)有
$$
 S_R\asymp R^6a,\qquad g(\lfloor R/100\rfloor)\lesssim a,\qquad
 \max_{y\in Q_{2R}}(Gf)_y\lesssim\sqrt a .
$$
方差下界可只在中央半盒求第一个点，再取距它不超过 $R/2$ 的第二个点。先令 $R$ 足够大。

半径 $n$ 在 $[R/8,R/4]$ 的整数间均匀抽取，以 $u$ 为中心，开迹由 $u$ 通到 $v$。对 $0\le l\le R/100$ 的整数，逐面按首次失败点距该面的深度 $j$ 分类。在 $j<l$ 时使用[浅层切路](foldcharge.md#浅层用差分)，在 $j\ge l$ 时使用同文的访问事件界，包括 $l=0$ 的情形。这样得到
$$
 m\le C R a^2\sum_{0\le j<l}(j+1)g(2j)
       +\frac C R \left(\sum_{j=l}^{R}g(2j)\right)
                      \sum_{y\in Q_{2R}} H_{uv}(y).                     \tag{4}
$$
为核对第一项，每层每面计 $O(R^2)$ 个点，入步的镜像二点差至多 $C(j+1)a/R$，余段至多 $Ca$。这个估计只要求 $v$ 与盒子相距至少固定倍数的 $R$，不要求 $u,v$ 在坐标轴上。第二项中，给定 $y$ 和有向面后 $j=n\mp(y_i-u_i)$，每个深度至多出现一次。固定 $R$ 后所有这些有限个停止实验均先在有限自由图计算，再分别送盒界到无穷。式 (4) 只含自旋矩。若第一项至多 $m/2$，按 $f_u f_v$ 求和并使用 $H_{uv}\ge0$ 得
$$
 Z_f\ge c\frac m a\frac R{\sum_{j=l}^{R}g(2j)} .                       \tag{5}
$$

## 全尺度下界

[临界反射下界 (3)](../os/reflection.md)给 $m\gtrsim R^{-3/2}/A$。这一步由 $\beta_\chi$ 处发散的磁化率排除反射后的严格收缩。另有 $a\le A R^{-3/2}$，$g(2j)\lesssim A(1+j)^{-3/2}$。取
$$
 l=\lfloor c_1 R A^{-8}\rfloor .
$$
因 $A\ge1$，$c_1$ 可固定得足够小。(4) 第一项至多 $C R a^2 A\sqrt l\le m/2$，当 $l=0$ 时它为零。由 (5) 及 $1+l\ge c_1 R A^{-8}$，
$$
 Z_f\ge c A^{-2}\frac R A\sqrt{1+l}
       \ge c R^{3/2} A^{-7},\qquad
 \sum_{Q_{2R}} H_f(y)^2\ge c A^{-14}.                                  \tag{6}
$$

需要将这个下界和四阶亏损接起来。[奇数标记证明](jointgate.md)式 (1) 中取 $W=Q_{2R}$，$g$ 这个尺度参数取为 $A R^{-3/2}$，$p=3/2$。该文定理只对 $p<3/2$ 陈述，因此这里单独给出边界处的二矩迭代。固定 $R$ 先在大自由盒用盒内方差定标，前述 $Gf$ 界在盒子充分大时常数至多放大两倍。$G$ 上界由自由单调性不变。

按该文取共同访问数 $N_D$，它只在两条开迹实现同号配对的事件上计数，该事件的质量是当前有限盒中的 $d_R$。该文式 (4)、(5) 的计数不使用 $p<3/2$。在边长 $r$ 的二进立方体 $D$ 内，有
$$
 \mathbb E N_D\le C r^3 A^2/R^3 .
$$
令 $L=2^{\lceil\sqrt{\log_2(2R)}\rceil}$。对 $r\ge L$ 分成边长 $r/L$ 的子盒 $D_i$，取该文五点有序同向或逆向元组数 $T_5$。式 (5) 给
$$
 \mathbb E T_5\le C r^{15} (A^2/R^3) (A^2 L^3/r^3)^4
        = C L^{12}(r/R)^3 A^{10}.
$$
逐样本或有 $N_D^2\le C\sum_i N_{D_i}^2$，或有 $N_D^5\le C T_5$。后者在 $N_D>A^2$ 时可除以 $A^6$ 估计平方，其余用 $N_D^2\le A^2 N_D$。因此
$$
 \mathbb E N_D^2\le C\sum_i\mathbb E N_{D_i}^2
                    +C L^{12}(r/R)^3 A^4 .
$$
$r<L$ 时用 $N_D\le L^3$ 即可去掉子盒项。由边长与 $R$ 可比的覆盖盒开始，层数至多 $C\sqrt{\log(2R)}$，每层的体积和不变。迭代得到 $\mathbb E N_W^2\le C A^4\exp(C\sqrt{\log(2R)})$。用事件支撑和 Cauchy–Schwarz，再取自由极限，
$$
 \left(\sum_{Q_{2R}}H_f^2\right)^2
 \le C d_R A^4 \exp(C\sqrt{\log(2R)}).
$$
代入 (6) 即得 (1)。有限多个小尺度由 $d_R\gtrsim a_R>0$ 补齐。当 $s=3/2$ 时 $A_R=R^{o(1)}$，故 (1) 给出所述全序列结论。

## 严格增长的纪录

在 (2) 的假设下，$m\gtrsim a$。确实，取固定小 $\delta>0$ 使 $X_{\lfloor\delta R\rfloor}\le X_R/2$，则 $g(\lfloor\delta R\rfloor)\gtrsim a$，而 $g(\lfloor\delta R/2\rfloor)\lesssim_\delta a$。由 $g$ 的对数凸性延伸至 $6R$ 即可。此处有 $g(2j)\lesssim a(R/(1+j))^p$，$D_R\gtrsim 1$，后者用 $X_1\ge1$ 得出。取
$$
 l=\lfloor c_2 R D_R^{-1/(2-p)}\rfloor .
$$
选取足够小的 $c_2$，(4) 第一项至多 $C a D_R(l/R)^{2-p}\le m/2$。又 $p>1$ 给 $\sum_{j=l}^R g(2j)\lesssim a R^p(1+l)^{1-p}$。从 (5) 得
$$
 Z_f\ge c a^{-1}D_R^{-(p-1)/(2-p)},\qquad
 \sum_{Q_{2R}}H_f(y)^2\ge c D_R^{-p/(2-p)}.                             \tag{7}
$$
现在可用[奇数标记上界 (2)](jointgate.md)，其 $g$ 取 $a$、$W=Q_{2R}$。即得 (2)。沿上述纪录有 $\limsup\log D_R/\log R\le 3-2s$，$\log\log(e/d_R)=o(\log R)$ 由单点下界即知。再令 $p\downarrow s$，得到 (3)。

## 余下的距离

(4) 只需二点及同号融合，(6)、(7) 用到了真实三维临界几何。它们和 (1)、(2) 并没有给出 $\limsup d_R>0$。在边界增长情形，仍有共同访问在越来越小的子盒中集中的可能。在严格增长纪录上，(7) 与排除高斯所需的 $cD_R$ 下界之间还差一个 $D_R^{2/(2-p)}$ 因子。这条四点路线也未得到自由侧壁硬端扭转刚度的上界。
