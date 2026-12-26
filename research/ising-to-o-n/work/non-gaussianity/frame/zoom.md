# 放大小盒中的双弱端

**研究推导，待复核。** 三维零场最近邻单位球面，固定整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度偶周期热力学极限。设 W。取[小盒占时](../onset/visit.md#远处小盒)的 $D,x,x',t,R,s$，其中 $t\to\infty$，纪录指数 $3/2<\rho<2$。两外点可以重合。目标是若真桥在整盒中极少有第二次时间，则可以在较小的盒子里保留同一现象，同时让两枚同号腿在分开接入时满足[实际质量归一 (1)](rare.md#接口)。不要求外端分离或多尺度振幅可比。

## 结论

写 $V$ 为实际磁二点，$z=s^1+\mathrm i s^2$，$g_l,b_l,a_l,d_l=b_l/a_l$ 用[指定端点](../onset/pin.md)的记号。令
$$
   U(i,j)=\langle z_x z_{x'}\bar z_i\bar z_j\rangle,\qquad
   \Lambda=b_R^2/d_s,\qquad m_l=l^3 b_l ,
$$
两端重合时取 $d_s=1$。可先取子列，再取 $u$ 沿某个二进序列趋零，令 $r=ut$。$r$ 仍满足同一类纪录，可先把指数稍微加大到某个 $\rho'<2$，常数独立于 $u$。存在 $D$ 中的一列格点 $o$，距各面至少 $c t$。在这些点用
$$
           f_i^r=f((i-o)/r)/(r^3\sqrt{g_r})
$$
作内窗。在两次极限中可取对角列，使对任意固定光滑紧支 $f,g$ 有
$$
  \begin{aligned}
      V(x,f^r)/\lambda&\to\int f,\qquad
                V(x',f^r)/\lambda'\to\int f,\\
      \langle z_x z_{x'}\bar z_{f^r}\bar z_{g^r}\rangle/(2m)
                      &\to\int f\int g,\qquad
      \lambda,\lambda'\asymp g_R/\sqrt{g_r},\quad
                          m\asymp\Lambda/b_r .
  \end{aligned}                                                     \tag{1}
$$
因此接入后的末图满足[磁矩恢复 (2)](rare.md#接口)。这里 $m$ 是双臂质量的单位，$m_l$ 是实际时间单位。

在任一固定非空开盒 $E$ 上，读直连外端的真实桥 $\mu_{xx'}$，有
$$
 \boxed{\qquad
       \frac1m\int \frac{T_{o+rE}}{m_r}\,d\mu_{xx'}\asymp_E 1,\qquad
       \frac1m\int \left(\frac{T_{o+rE}}{m_r}\right)^k
                          d\mu_{xx'}\lesssim_{E,k}1
                     \qquad(1\le k<\infty).
       \qquad}                                                       \tag{2}
$$
其中常数可依赖固定的测试盒。若原列满足
$$
      \frac{b_t}{\Lambda}\int(T_D/m_t)^2\,d\mu_{xx'}\longrightarrow0 ,
                                                                    \tag{3}
$$
则 (2) 的 $k>1$ 各项也趋零。(3) 就是[一次时间重权下缺少二次下界 (6)](../onset/visit.md#分格与带一访的条件律)的反设。其传递只在先固定 $u$ 时使用。在 (2) 下，不能略去时间改为估计 $m^{-1}\|\mu_{xx'}\|$。

## 同时有下界的尺度

先平移 $D$ 的中心到原点，取 $D/t$ 内固定紧立方体 $B$，有非空内部。对 $i/t,j/t\in B$，由[两团双边比较 (1)](../onset/pin.md#结论)，
$$
              U(i,j)\lesssim\Lambda/d_t,\qquad
              U(i,j)\gtrsim\Lambda/d_t\quad(|i-j|\asymp t).
$$
需要在任意小的一列固定倍率下仍保留第二式的统一常数。取[磁链核 (2)–(3)](../tensor/apply.md#结论)的共同子列，内端尺度 $t$ 的磁核与二荷核分别记作 $G,K$。则对每个固定二进 $u\in(0,1]$，
$$
         b_{ut}/b_t\longrightarrow\sqrt{K(u e_1)}
                         \asymp G(u e_1)
                         =\lim g_{ut}/g_t
$$
中间的比较常数独立于 $u$。取 $\rho<\rho'<2$。下面的正序列
$$
         u^{\rho'}\sqrt{K(u e_1)}
$$
随 $u\downarrow0$ 趋零，故可选无穷多 $u$，在所有不大于 $u$ 的二进数中以上式在 $u$ 最大。对每个这样的 $u$，在充分晚的列中都有
$$
           b_l\le C(ut/l)^{\rho'} b_{ut}\qquad (1\le l\le ut).
$$
事实上先只比较 $v t=l$、$v\le u$ 二进。任一固定有限表直接取极限，剩余小 $v$ 用原纪录中的 $C_0 v^{\rho'-\rho}$ 作一致尾界。整数距离用轴向单调处理。于是 $d_{ut}\asymp d_t$，由[普通增长](../twoplane/regular.md)，并且对 $u t/4\le |i-j|\le u t$ 有
$$
                  U(i,j)\gtrsim\Lambda/d_t                         \tag{4}
$$
对这些 $u$ 一致。若原 $t$ 还满足某个 $1<\eta<3/2$ 的可积纪录，则把选取指数换成 $\eta<\eta'<3/2$ 即可使 $r$ 也保留可积纪录。

## 在共同的 Lebesgue 点放大

把 $D$ 内位置按 $t$ 缩小，在 $B$ 上按格胞延拓各表。令
$$
        A(i,j)=(d_t/\Lambda)U(i,j),\qquad
        a(i)=A(i,\sigma)/\sqrt{A(\sigma,\sigma)}
$$
其中 $\sigma$ 是 $B$ 上规范的体积。分母由两处有固定间隙的小盒得到统一正底，$A,a$ 一致有界。并且
$$
                       a\otimes a-A\succeq0.                       \tag{5}
$$
的确固定两枚正腿以后，负荷源的二次多项式为
$\langle z_x z_{x'}\exp(\bar z_h)\rangle=U(h,h)/2$。由[平面源稳定性](../../continuity/cone-source.md#两个独立荷源及定向作用)，取正源微分再特化，得到实稳定齐次式。从 $\sigma$ 沿任意实方向作二次式，判别式非负即得 (5)。例如可先从实方向沿 $\sigma$ 作单变量多项式，支撑内 $\sigma$ 严格正。也可先在有限图用 (5) 后取极限。

取子列使 $A,a$ 以及 $V(x,i)/g_R,V(x',i)/g_R$ 分别弱星收敛到 $A_*,a_*,h,h'$。后两项一致有固定正下界和上界。$a\otimes a$ 的极限是 $a_*\otimes a_*$，先用乘积测试即可。故 $P=a_*\otimes a_*-A_*$ 是正半定有界核。存在可分 Hilbert 空间中的可测向量函数 $v$，使
$$
             P(y,z)=v(y)\cdot v(z)\quad\text{几乎处处},\qquad
                       \|v(y)\|^2\le\|P\|_\infty .
$$
确实用 $P$ 的二次型完成 $L^2(B)$，先除去零空间。规范小胞指标在此空间的范数至多 $\sqrt{\|P\|_\infty}$，对任一 $L^2$ 正交基的像张成的可数稠密线性包，二进细分时的内积由标量微分定理有极限，得到弱极限 $v(y)$。对格胞常数测试积分即还原原来的向量。以二进格胞对核取条件期望再取限，或直接用内积，便得表示。

取 $B$ 内部 $v,a_*,h,h'$ 的共同 Lebesgue 点 $y$，$v$ 用范数微分。该性质也可先用有限个正交坐标，再对平方范数用标量微分。于是沿 $u\downarrow0$，任意固定紧集上
$$
              A_*(y+u p,y+u q)
                       \longrightarrow c=a_*(y)^2-\|v(y)\|^2
                                  \quad\text{于 }L^1(dp\,dq).
$$
虽然两个变量都趋于同一点，这里仍是对两个独立的体变量积分。(5) 是能用一处 Lebesgue 点的原因。对 $1/3<|p-q|<2/3$ 先用 (4) 传到 $A_*$，知 $c>0$。

以 $o$ 为距 $t y$ 最近的格点，取
$$
       \lambda=h(y)\,\frac{g_R}{\sqrt{g_r}},\qquad
       \lambda'=h'(y)\,\frac{g_R}{\sqrt{g_r}},\qquad
       m=\frac{c\Lambda}{2d_t g_r}.
$$
对各固定 $u$ 先送格距，再令 $u$ 趋零，即得 (1)。在选定的二进列上，$d_tg_r\asymp b_r$。内窗用可数稠密表取对角列，一致有界的缩放核保证可传到其余光滑窗。内磁场另按 $r$ 的一致纪录再取磁链子列；极限核为正 Yukawa 混合，故[实际质量接口](rare.md#接口)的每项均满足。取普通周期图逼近时先固定每组位置与半径，再取充分大的体积，所有有限阶磁量和 (1) 都可保留。对未预设有热力学极限的桥测试，以上任取充分大的逼近均可再取子列。

## 直连桥的时钟

对每一固定测试盒先上盖和下放固定个 $r$ 级子盒，按[指定端点小盒矩 (1)](../onset/visit.md#远处小盒)用 $r$ 处的一致纪录，乘回普通桥总质量 $V(x,x')$，即为 (2)。若 (3) 成立，对于每个固定 $u$ 和 $o+rE\subset D$，比较
$$
             \frac{b_r}{b_t}\left(\frac{m_t}{m_r}\right)^2
$$
只需依赖 $u$ 的常数，故可同时令小盒二次项趋零。更高阶用 (2) 和插值。对可数个逐步扩大的盒子取对角列即可覆盖所有固定盒子。

从而要补[小盒下界](../onset/visit.md#分格与带一访的条件律)，在 W 下可以专门考虑双臂按真实质量恢复末图磁矩而直连桥满足 (2)–(3) 的情形。这里的双臂从 $x,x'$ 各接一枚**普通**内窗端点，直连桥的一次标记则要求两端在一个**格点**接合。不能仅用 (1) 把两者互换。
