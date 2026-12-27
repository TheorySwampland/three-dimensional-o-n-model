# 磁轨道导数的平方界

**研究推导待复核。** 三维临界最近邻自由 XY。在[任一磁聚点的轨道](../pairsector/orbit.md)上，写 $\theta=\operatorname{tr}T=-3\Theta^E$，$S_t\Phi$ 表以 $e^t x$ 代 $x$ 后重新归一。用单色分离二点在单位距离归一，记 $a(r)^2=\langle\Phi^1(0)\Phi^1(r e_1)\rangle$。取
$$
        A(\Phi)=\langle\theta(e_1)\theta(0)\rangle,\qquad
        d(r)=\sup_{v>0}\min\{v/r,r/v\}^{\nu}
                         \sqrt{A(S_{\log v}\Phi)} ,
        \qquad d_\Phi=d(1) .
$$
$\nu>0$ 可取任意充分小的常数。以下不假定 W。关键是将单镜测出的量线性地用在一枚磁点附近的**接触余项**上。

## 结论

对任意固定互离磁点表的矩或任意固定光滑紧支磁窗的矩 $\mathcal F$，包括窗的任意重叠，有
$$
 \boxed{\quad
  \left|\frac{d}{dt}\mathcal F(S_t\Phi)\right|^2
         \le C_\mathcal F\, d_{S_t\Phi}^{\,2}
         \le C'_\mathcal F \int_{\mathbb R} e^{-2\nu|u|}
                                A(S_{t+u}\Phi)\,du .
       \quad}                                                     \tag{1}
$$
常数对聚点一致。对点表可取任一互离紧集上的共同常数。特别
$$
       \int_a^b \left|\frac{d}{dt}\mathcal F(S_t\Phi)\right|^2dt
            \le C_\mathcal F\left(1+\int_a^b A(S_t\Phi)\,dt\right).
$$
这给[轨道耗散 (2)–(3)](../pairsector/dissipation.md#对归一磁读数的控制)的指数 $\beta=1/2$。估计本身没有给出轨道总变差有界。

由定义 $d(rs)\le \max(s^\nu,s^{-\nu})d(r)$，且 $d(r)=d_{S_{\log r}\Phi}$。$d_\Phi$ 在聚点集上连续，因为 $A$ 连续有界，取上确界的尾部一致趋零。又由[迹的反射平方 (6)](../pairsector/orbit.md#迹的单个正数)，
$$
          v^{-6}A(S_{\log v}\Phi)
             =\|e^{-vH_0/2}\theta(0)\Omega\|^2
$$
非增。在 $[\log v-1,\log v]$ 上积分便给 (1) 第二个不等式。以下只须做 $t=0$。

## 从一张镜面到自由预测

用[单镜比较](../stress/gate.md)的 $m_s,t_h$，将物理长度乘当次格距倒数后取整。$m_s$ 是在自由 $Q_{4s}$ 中，给定 $\partial Q_s$ 后预测的绝对值均值。$t_h$ 是全格自由态下对坐标面 $x_3=h$ 的反射范数。对一枚原点处的 $\theta$，有支撑半径趋零的有界原格实现 $Z$，使得
$$
              \limsup m_s(Z)\le C s^{-3}d(s)
                                   \qquad(s>0).                    \tag{2}
$$
这里允许先对给定有限多半径取实现，或在对角线上对一切固定半径使用同一实现。实现与任意固定正距磁柱的配对都趋向相应的迹配对。由此有
$$
     \|B_s(\theta)\|\le C s^{-3}d(s),\qquad
        \|E[\theta(0)\mid\mathcal Y_{0,s}]\|_1
                                \le C s^{-3}d(s),                 \tag{3}
$$
前者是[双侧热隙板](trace.md)，后者是[真实球面芽](../pairsector/primitive.md#结论)上的代表。若 (2) 中要除以一份随聚点趋零的正 $d_\Phi$，先在每份聚点上单独送逼近，再取足够慢的对角线。

确实取物理半径 $u\downarrow0$ 的球面代表 $W_u$，有 $\|W_u\|_p\le C_p u^{-3}$，无穷小球之外的预测保持相容。先在高度 $u^{-4}$ 截断，再在 $2u$ 球内以同样高度的有界连续磁柱作二阶逼近，误差可取 $O(u^N)$，$N>0$ 任意固定。第一步用足够高的固定矩。可对内部 $O(2)$ 投影。按磁聚点选取的原格列实现该柱，记为 $Z_u$，支在 $Q_{3u}$。固定 $u$ 后，对 $6u\le h\le s$ 有
$$
       t_h(Z_u)=(2h)^{-3}\sqrt{A(S_{\log(2h)}\Phi)}
                                  +O(u^N)+o(1).
$$
这是对 $W_u$ 及其镜像各留正距的真配对。两者相乘可用磁柱逼近，与双热隙的两枚迹一致，因为每端作为磁反射空间向量已在外侧稠密磁词上识别。反射范数的逼近误差至多为普通二阶误差。固定磁柱的镜面极限对上述 $h$ 一致，可用原格正转移的单调性及极限平移连续性取有限网。

在[六条短方臂 (11)](../screen/crossbox.md#任意幂的传递)中取 $\alpha>4$，$\nu<1$，得
$$
 \limsup_{\text{格距}\to0}m_s(Z_u)
      \le C_\alpha\left[
          (3u/s)^\alpha u^{-4}
          +\sup_{6u\le h\le s}(h/s)^\alpha (2h)^{-3}d(2h)
          +O(u^N)\right].
$$
因 $d(2h)\le C (s/h)^\nu d(s)$，送 $u\downarrow0$ 即得 (2)。只在二幂半径上取共同对角线也够，中间半径由所引 (11) 证明中的 $m_s\le C m_l$（$l\le s$）补上。固定正距配对先用 $W_u$ 的塔式再逼近即可。对双热隙用[整板界 (1)](../stress/sandwich.md)取半径 $s/16$，在板两端稠密磁词上传递。球外一阶预测则由 $M_{s/2}\le C m_{s/2}$ 和有界磁柱对偶给出。这证明 (3)。同法平移到任意中心，板的法向在聚点上可按欧氏协变任取。

## 一荷读数的自由盒版本

这里在原格先用格步尺度。设 $D$ 支在 $Q_l$，内部转动下带正一荷，$m_l(D)\le L$。用 $z_0$ 表中心单位复自旋，$a_l$ 表[原格一荷单位](../aperture/kernel.md)。对充分小的固定 $\kappa>0$，有一个与 $R$ 无关的复数 $c(D)$，使得
$$
 \begin{aligned}
     |c(D)|&\le C L/a_l,\\
     |E[(D-c(D) z_0)F]|&\le
               C L\,\frac{a_R}{a_l}(l/R)^\kappa\,\|F\|_\infty
                                           \qquad(R\ge C l).        \tag{4}
 \end{aligned}
$$
$F$ 可读 $Q_R$ 外全体真自旋。关键在于右边只用自由盒的一阶量，$D$ 无需一致有界。

先设 $\|D\|_\infty\le L$。对[真实边缘主项 (1)–(2)](../aperture/principal.md#两种真实预测)的近似密度，按荷只保留 $E[D\bar B_l]H_R a_R/a_l$。由 $a_R H_R=E[z_0\mid Y_R]$ 和总变差误差即有 (4)。设这里的误差指数为 $\kappa_0$。另有
$$
      a_l/a_R\le C(R/l)^\delta,\qquad \delta<3/4 ,
$$
见[双端幂 (1)](../aperture/kernel.md)。

一般情形用[逐层截断](../stress/trim.md)末节的两道切口。固定足够大的整数 $b$，$l_j=b^j l$，取 $\delta<q<1$。由该文的 (1) 和[小洞 (2)](../stress/hole.md)，可依次写
$$
  D_0=D,\qquad D_{j+1}=D_j-B_{j+1},\qquad
     m_{l_j}(D_j)\le L b^{-qj},\qquad
     \|B_{j+1}\|_\infty\le C L b^{-qj}.
$$
$B_{j+1}$ 是 $D_j$ 在 $\partial Q_{l_{j+1}}$ 上的预测，按模截断，保留荷与相位。确切地，预测模至多 $C_0 L b^{-qj} v$，其中 $v$ 是切去 $Q_{8l_j}$ 后相对未切壳律的密度，$C_0$ 与 $b$ 无关。以 $2 C_0 L b^{-qj}$ 为截断高度，所余一阶量至多 $C L b^{-qj-1}$，选 $b$ 使 $C b^{-1}\le b^{-q}$。这一步已经足够，无需反向密度的二次矩。

令 $c(D)=\sum_{j\ge0} c(B_{j+1})$，其中各项取有界版本。级数绝对收敛，因 $a_l/a_{l_{j+1}}\le C b^{(j+1)\delta}$。取 $\kappa<\min(\kappa_0,q-\delta)$。停止在最大 $J$ 使 $l_J\le R/C_*$，其中 $C_*$ 足以用有界版本并大于八。之前各步的误差和由 $\sum b^{j(\delta+\kappa-q)}<\infty$ 得到。未用的系数尾乘 $C a_R\|F\|_\infty$ 后也满足 (4)。余下 $D_J$ 自身与 $F$ 配对至多 $C L b^{-qJ}\|F\|_\infty$，由[一次外切 (2)](../stress/trim.md#一步截断)给出。因 $l_J\asymp R$ 且 $a_R/a_l\gtrsim(l/R)^\delta$，这也够用。

## 单磁接触的相对误差

令 $\dot k_\Phi(r)=r k_\Phi'(r)$，记号见[单磁接触 (1)](../pairsector/orbit.md#单磁接触是有界轨道函数的导数)。对 $|n|=1$、$R\ge C r$ 及半径 $R$ 球外的任意有界磁读数 $F$，有
$$
 \boxed{\quad
  \begin{aligned}
       |\dot k_\Phi(r)|&\le C d(r),\\
       |r^3\langle\theta(y+rn)\Phi^a(y)F\rangle
              -\dot k_\Phi(r)\langle\Phi^a(y)F\rangle|
          &\le C d(r) a(R)(r/R)^\kappa\|F\|_\infty .
  \end{aligned}
      \quad}                                                       \tag{5}
$$
用真实球面代表读分离配对。缩小 $\kappa$ 只改变常数。

先令 $y=0$，取 $\Phi^+=\Phi^1+i\Phi^2$。用半径 $r/16$ 的[有界点代表 (3)](../pairsector/germ.md#一枚奇读数投到磁腿)读 $\Phi^+(0)$，以高度 $C a(r)$ 的有界一荷磁柱逼近，支在 $r/8$ 球内。令 $D$ 为该柱与 $r^3 Z_u(rn)$ 的原格实现之积，后者用 (2) 中的迹逼近。按物理尺度取 $l=4r$，有
$$
                    \limsup m_l(D)\le C d(r)a(r).
$$
确实对 $m_l$ 用任意模至多一的外壳测试，先在 $rn$ 周围半径 $r/64$ 处作预测，再切其四倍盒。此切口离磁柱及外壳均有固定余量，故[删边支配](../stress/volume.md#一张切口的代价)与 (2) 即够。可以先固定磁柱，再送 $u$，随后送磁柱逼近误差至零。该乘积与所有远端柱的配对按球面代表相容性给出所需的分离核。

用 (4) 后按聚点的磁归一把 $z_0$ 换成 $\Phi^+(0)$，于是主项系数有界于 $C d(r)$。具体地，若格点复磁归一因子为 $c_*$，则 $c_* a_l\asymp a(4r)\asymp a(r)$，系数为 $c(D)/c_*$。$c_* z_0$ 与外部柱的配对用[位置差分及缩点](../pairsector/germ.md#一枚奇读数投到磁腿)传极限。取一次系数子列即可对任一固定外部磁柱得到 (5) 的形式。球盒半径只需固定倍数调整。由对偶和稠密性可换成全部有界外测。

系数唯一，可取 $|z|=2R$ 的 $\overline{\Phi^+(z)}$ 作测试，用半径 $R/4$ 的代表使 $\|F\|_\infty\le C a(R)$。除以 $\langle\Phi^+(0)\overline{\Phi^+(z)}\rangle\asymp a(R)^2$ 后令 $R\to\infty$，误差趋零。此极限等于 $\dot k_\Phi(r)$，因为在 $S_{\log(2R)}\Phi$ 上用[互离表的接触式 (2)](../pairsector/orbit.md#单磁接触是有界轨道函数的导数)，固定两磁点距为一，接触半径为 $r/(2R)$，再按 $k$ 的跨场尺度关系换回即可。实、虚部分别给两色。

## 远端的相对误差

设 $F$ 是半径一球内反号偶的有界磁读数，$R=|y|\gg1$。有固定 $\epsilon>0$ 使
$$
            |\langle\theta(y)F\rangle|
                       \le C R^{-4-\epsilon} d(R)\|F\|_\infty .
                                                                    \tag{6}
$$
由迹的一点为零，先将 $F$ 中心化。取法向 $y/R$，在 $y/2$ 处反射。迹端范数为 $R^{-3}\sqrt{A(S_{\log R}\Phi)}$。另一端的镜像平方中，原件和镜像各自在半径 $cR$ 处先作外部预测，两个球互离，故都可替换。可用[开区分隔](../aperture/local.md#开集分隔)给定两个留白小环，或直接在原格给定两只互离立方壳后过极限。按[普通二荷预测 (3)](../aperture/kernel.md#完整外部预测)，每份预测二阶范数至多为 $C R^{-1-\epsilon}\|F\|_\infty$。两次 Cauchy 即得 (6)。改成任意固定支撑球只改变常数。这里用镜面把两端各自的改进相乘，避免对 (3) 中球面代表的一阶界作插值。

## 绝对积分与全部磁碰撞

取[归一响应 (5)](../pairsector/orbit.md#绝对可积的归一响应)中的 $F=\prod_j\Phi^{a_j}(x_j)$，$M=\langle F\rangle$，$L_\Phi(y)=\chi(y)\langle\theta(y)\Phi^1(0)\Phi^1(e_1)\rangle$。采用[磁碰撞上盖 (4)–(6)](contact.md#互离点的一致上盖)的记号
$$
 d_j=\min(1,\min_{i\ne j}|x_j-x_i|),\qquad
 D=\min_j d_j,\qquad P(X)=\prod_j d_j^{-\delta},\qquad
 r_*=\min_j|y-x_j|.
$$
这里 $X=(x_1,\ldots,x_m)$ 位于给定有界集内。取
$0<\nu<\min(\kappa,\epsilon,1)$。则
$$
   \int_{\mathbb R^3}
       \left|\langle\theta(y)F\rangle-M\sum_j L_\Phi(y-x_j)\right|d^3y
                         \le C_m d_\Phi P(X) D^{-\nu} .            \tag{7}
$$

* 在各 $|y-x_j|=r<c_0d_j$ 的球内，$c_0$ 足够小，用 (5) 及其余各点半径 $d_i/16$ 的有界代表，得主项 $r^{-3}\dot k_\Phi(r) M$，误差至多 $C_m d(r)r^{-3}(r/d_j)^\kappa P(X)$。参考项 $M L_\Phi(y-x_j)$ 有同一主项和不大的误差，因为此时 $\chi=1$。两项相减后用 $d(r)\le r^{-\nu}d_\Phi$ 积分。其余参考项都在各自小球外。
* 在一只固定大球内去掉上述小球。对磁点用与上段同类的小球代表，半径可取 $c_0 d_j/16$，留出距 $y$ 至少 $r_*/2$ 的空隙。用 (3) 的一阶预测，得 $C_m r_*^{-3}d(r_*)P(X)$。积分至多 $C_m d_\Phi D^{-\nu}P(X)$。每份参考项在自身小球外同样估计，$\chi$ 使第二枚参考磁点附近无须计费。
* 大球外用 (6)，所有磁点换成有界代表之积。奇数个磁点时反号使配对为零。$d(R)\le R^\nu d_\Phi$ 使这一段可积。各参考项同样处理。

由归一响应公式得点表的 (1)。对任一固定光滑窗，$P(X)D^{-1}$ 局部可积，见[最近邻有向图 (6)](contact.md#磁点之间的全部碰撞)。所以 (7) 对全部重叠配置可再积分。对尺度导数可先把点表公式在紧的时间段上积分，使用 (7) 交换积分顺序，再由连续性作差商极限。无须对碰撞集选取额外接触项。

这里还得到一个适用于相对极限的结论。对任何 $d_{\Phi_n}>0$ 的聚点列，若 $\theta_{\Phi_n}/d_{\Phi_n}$ 在所有分离磁配对上都有极限，且 $\Phi_n$ 收敛，则 (7) 左侧括号除以 $d_{\Phi_n}$ 后可逐点传入响应公式。对固定互离表，在每个小球用第一项的 $C_X r^{-3+\kappa-\nu}$ 上盖，外部用 (6)，中部用 (3)。对重叠窗再用 (7) 的可积上盖。相对极限能否非零尚需另证。
