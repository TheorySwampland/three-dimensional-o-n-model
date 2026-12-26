# 接近临界的真竖边图上，有号投影的定量界

**研究推导，待复核。** 采用[补偿磁场](../duplicate/approach.md#参数)的条件。固定有限 $N\ge3$，三维最近邻零场单位球面在偶周期磁化率端点先取该温度的偶周期热力学极限，W、可积二荷纪录及主磁窗的共同子列。下面不要求非主模压强与其预测值的超额小。只设
$$
          \eta^N\mathbb E e^{U+q_* B}\le C_*,
       \qquad \tfrac12\le q\le q_*\le1,\qquad
       s=1-q\ge\tau=\eta^2,\qquad \epsilon=\sqrt{\tau/s}.
$$
特别可以取 $q=q_*$。$U=M\cdot M'$，$M=Y_v$，$v>0$ 是单层单轴协方差 $K$ 的单位主特征向量，$Kv=v$，$B=\sum_iY_i\cdot Y'_i-U$。真实双层图 $Q$ 的权为
$$
     e^{q(U+B)+s h\cdot(M+M')-s|h|^2}/J_q(h),
                             \qquad \eta |h|\le L .
$$
$h$ 平行第一轴，第二轴记为横轴。取 $X_i=\sqrt s(Y_i-v_i h)$，$X'_i$ 同理。$V=(X_v+X'_v)/2$，$\Gamma_a$ 是第 $a$ 轴的两层 $X,X'$ 合并的中心协方差矩阵，$f=(v,v)/\sqrt2$。

## 结论

对任意非负实空间列 $w$，任意一轴 $a$，有
$$
 \boxed{\begin{aligned}
   \operatorname{Var}_{Q}\!\big(X_w^a-(v^{\mathsf T}w)V_a\big)
       &\ \lesssim\ s\,w^{\mathsf T}K w+\epsilon (v^{\mathsf T}w)^2 ,
       \\
             \|\Gamma_a-ff^{\mathsf T}\|_{\mathrm F}
       &\ \lesssim\ \sqrt{s}+\sqrt\epsilon .
 \end{aligned}}                                                     \tag{1}
$$
常数可依赖 $L,C_*$ 和所取序列。这把[补偿图的协方差 (4)](../duplicate/approach.md#结论)右边的 $s\,\mathbb E_Q B$ 去掉。第二行的两个幂都可在中间段按 $dq/(1-q)$ 一致积分，先取 $s$ 的小上界，再取 $s/\tau$ 的大下界时积分可任意小。次数或压强的公式中仍有一条非主对角迹，不能直接用第二行上控。

## 非负磁窗减去近高斯的磁窗

先证明有限图列上的引理。允许确定半径和任意实外场，至少两根共同的空轴。取同一空轴上的两个非负窗 $H,Z$，窗可以随图变。假设
$$
       \mathbb E Z^2\le C,\qquad -\operatorname{cum}_4 Z\le C e^4,
                     \qquad \Pr\{|H-Z|\le b\}\ge p_0>0 .
$$
$e,b\ge0$，这里 $e$ 是亏损的四次根尺度。则
$$
            \boxed{\qquad
               \sigma^2:=\mathbb E(H-Z)^2
                         \lesssim_{C,p_0} b^2+e .
                     \qquad}                                       \tag{2}
$$
有号窗本身没有假设 Lee–Yang 性质。证明要处理的是 $\sigma$ 也趋零时如何把该性质传给归一余量。

先记一个原子检验。两根空轴上同一窗给旋转不变向量。若其单坐标有正方差且有 Lee–Yang 根乘积
$$
      \mathbb E e^{uX}=\exp(cu^2)\prod_j(1+\lambda_j u^2),
                       \quad c,\lambda_j\ge0,\quad \sum\lambda_j<\infty ,
$$
就不能在零处有原子。确实沿半径条件化，除原点外单坐标有密度，故特征函数在实无穷处趋于原点质量。若质量正，乘积只有有限多个非零根参数，再取实无穷极限迫使特征函数为常数，见[钉住磁窗的原子检验](../largefield/pin.md#正的弱磁窗)。该检验适用于这类向量的有界方差极限。归一后的非负窗有一致次高斯界，根参数总和有界，按降序抽列并将趋零的尾因子归入高斯项即可。

反设有一列 $\sigma>0$，$b=o(\sigma),\ e=o(\sigma^2)$。若 $\sigma\to\infty$，则 $H/\sigma$ 的二阶矩趋于一，弱极限有原点原子，由上段矛盾。因此可取 $\sigma$ 有界，$H$ 方差亦有界。置
$$
                    d=(-\operatorname{cum}_4 H)^{1/4}.
$$
从[两根磁窗的混合累积量](../largefield/gauss.md#两个正方向之间的矩阵)得如下稍细的形式。对 $j,k\ge1,\ j+k\ge4$，
$$
 \frac{|\operatorname{cum}(Z^{[j]},H^{[k]})|}{j!k!}
       \le C_1^{j+k}
       \begin{cases}
           e^{j-1}, & k=1,\\
           e^j,     & k=2,\\
           e^j d^{k-1}+
               \displaystyle\sum_{2\le l\le\min(j,k)}
                                     e^j d^{k-l}, & k\ge3 .
        \end{cases}                                                  \tag{3}
$$
这里零次幂计一。说明多保留的因子。在所引的行列式证明中令第一窗为 $Z$、第二窗为 $H$，有 $\|D\|\lesssim e,\ \|E\|\le\|E\|_{S_4}\lesssim d,\ \|E\|_{\rm F}\lesssim1,\ \|C_0\|_{S_4}^2\lesssim e$，各式均指逼近的上极限。若词中只有一段第二窗且 $k\ge3$，两个过渡矩阵用四范数、中间的 $E^{k-1}$ 用二范数，后者至多 $C^k d^{k-1}$。有 $l\ge2$ 段时，$2l$ 枚过渡矩阵各用 $2l$ 范数，其余 $E$ 保留算子范数。这给出 (3)，$k=1,2$ 用原界。

由 $\operatorname{cum}_4(H-Z)\ge-2\sigma^4$ 及 (3) 得
$$
               d^4\le 2\sigma^4+C(e d^2+e^2+e^4),
                   \qquad d\lesssim \sigma .
$$
于是每个固定 $m\ge4$ 都有
$$
     \operatorname{cum}_m((H-Z)/\sigma)
           =\sigma^{-m}\operatorname{cum}_m H+o(1).
$$
事实上 (3) 各项除以 $\sigma^{j+k}$ 后都趋零，因 $e=o(\sigma^2)$ 且 $l\le j$。纯 $Z$ 项用单窗乘积给 $O_m(e^m)$。奇数阶恒为零。

取 $H$ 的根参数 $\lambda_j$，令 $a_j=\lambda_j/\sigma^2$，按降序补零。则 $\sum_j a_j^2=d^4/(12\sigma^4)$ 一致有界。抽列使各 $a_j$ 趋于 $\alpha_j$，平方和趋于 $\sum\alpha_j^2+D_*$，$D_*\ge0$。对三次及以上幂和尾部一致小。故 $(H-Z)/\sigma$ 的各固定阶矩收敛到整函数
$$
              e^{u^2/2-D_* u^4/2}
                    \prod_j (1+\alpha_j u^2)e^{-\alpha_j u^2}      \tag{4}
$$
在零处相应的导数。二阶是归一化给出，四阶起用上述累积量。方差一给紧性，更高阶有界使弱极限保持各阶矩。取两根空轴的向量共同弱极限。单坐标极限以 (4) 为整个矩母函数，因对称性和 $\cosh$ 的非负级数，对任意实 $u$ 逐项积分即可。

特别 (4) 在实轴至少为一。取对数先得 $D_*=0$，再保留前 $n$ 个因子，除以 $u^2$ 后令 $u\to+\infty$，得 $\sum_{j\le n}\alpha_j\le1/2$。于是 (4) 本身是非负高斯系数的 Lee–Yang 乘积。原子检验给出矛盾，因为 $b/\sigma\to0$ 强制单坐标极限在零的质量至少 $p_0$。这证明 (2)。

## 真竖边图上的小值事件

取横轴 $a\ge2$。先记录不留 $q_*-q$ 余隙时的主模估计，
$$
    \operatorname{Var}_Q V_a=\tfrac12+O(\epsilon^2),\qquad
              -\operatorname{cum}_4 V_a=O(\epsilon^4).             \tag{5}
$$
纵向的第一式也成立。确实[补偿磁场 (2)](../duplicate/approach.md#结论)的上下界允许 $q=q_*$，因而在[单轴的作用](../duplicate/approach.md#增加一根轴的作用)取 $r=0,\ \zeta=1$，用 $J_q(h+y e_a/\sqrt s)/J_q(h)$ 直接得到该页 (11)。读主模沿轴的前四阶导数不用 $q$ 增量。具体地，把 $h$ 的当前轴分量撤掉，添加两层同轴共同场 $z\sqrt{s}$ 的对数配分是 $F(z^2)$，$F(u)=c u+\sum_j\log(1+\beta_j u)+\mathrm{const}$。$F(u)-u$ 在 $[0,(L+2)^2/\epsilon^2]$ 的振幅有界，由 (2) 放大固定 $L$ 即得。取 $u=1/\epsilon^2$，有
$$
     2 F(u)-F(2u)-F(0)=
      \sum_j\log\frac{(1+\beta_j u)^2}{1+2\beta_j u}\lesssim1 .
$$
故 $\sum\beta_j^2\lesssim\epsilon^4$。弦斜率及 $|F''|\lesssim\epsilon^4$ 给 $F'=1+O(\epsilon^2)$，在 $z=\sqrt s\, h_a$ 取导得 (5)。

第一行 (1) 对 $w=0$ 显然。将 $w$ 归一到 $v^{\mathsf T}w=1$，则 $w^{\mathsf T}K w\ge1$。断言有常数 $c,C>0$ 使
$$
           Q\big\{|X_w^a-V_a|\le C\sqrt{s\,w^{\mathsf T}K w}\big\}
                                                   \ge c .          \tag{6}
$$
在[主模积分 (6)](../duplicate/approach.md#同一场的竖边展开)的 $|u-h|\le1/\sqrt s$ 部分工作，积分变量改记为 $u$。先按 $e^{u\cdot M}$ 对两份起始单层独立加场。此处 $\eta |u|\le L+1$，故
$$
        \big\|Y_w-u\big\|_{L^2}\lesssim\sqrt{w^{\mathsf T}K w}.
$$
确实[非负窗场比较 (1)–(2)](strong.md#一张有限图上的比较)和真实场下的协方差上界控制方差。均值误差在场轴上至多 $C|u|^3\delta_w$，而 $\delta_w\lesssim\tau^{3/2}\sqrt{w^{\mathsf T}K w}$，正是[弱磁窗的一臂亏损](../largefield/pin.md#正的弱磁窗)。于是上式成立，$w=v$ 也一样。$B$ 在这些实场下紧，由[中心重叠](../largefield/pressure.md#初始强场的重叠)得到。故在该积分域可同时限于 $|B|,|M-M'|$ 有界及 (6) 括号中的事件，保持独立加场后概率至少一半。恢复差模式权 $e^{-q|M-M'|^2/4}$ 及 $e^{qB}$ 的成本有固定上界。主模积分的其余因子有统一正底，区域体积是常数乘 $s^{-N/2}$，而 $J_q(h)\lesssim s^{-N/2}$，这证明 (6)。

将 $H=X_w^a,\ Z=V_a$ 代入 (2)，用 (5)–(6) 即得 (1) 第一行的横向版本。在此图上任意纵向中心协方差的二次型都不超过横向的对应二次型，由[纵横差正半定](../larger/transverse.md#第三阶符号的微分式)得到。因此第一行也包括纵轴。

## 从有号偏差到平方和

置 $P=I-vv^{\mathsf T}$，记横向 $\Gamma_a$ 的同层块为 $A$。取 $w=v$ 时，$X_v^a-V_a$ 是差模式，方差由[两层差 (8)](../duplicate/approach.md#同一场的竖边展开)上控于 $Cs$。因而对 $w\ge0$，
$$
   w^{\mathsf T}PAPw\lesssim s\, w^{\mathsf T}K w+\epsilon(v^{\mathsf T}w)^2,
   \qquad w^{\mathsf T}Aw\lesssim s\, w^{\mathsf T}K w+(v^{\mathsf T}w)^2 .
$$
$A$ 能写成非负向量外积之和，在给定其余坐标和该横轴绝对值以后做[符号簇分解](strong.md#两次正分解)，纵场不改变条件符号的铁磁性。用后一式与 $A$ 作迹乘积，$\|K\|_{\rm F}\lesssim1$ 给 $\|A\|_{\rm F}\lesssim1$。同样对前式得到
$$
         \|PAP\|_{\rm F}^2
          =\operatorname{tr}(PAP A)
          \lesssim s\,\operatorname{tr}(K A)+\epsilon v^{\mathsf T}A v
          \lesssim s+\epsilon .
$$
按层交换对称性，$\Gamma_a$ 两个对角块相等。用 $P\oplus P$ 双侧压缩后的跨层块同样有此平方和界，由压缩后两块之和、差均半正定，它们的乘积有非负迹。纵向压缩由前节的半正定比较直接得到同一界。

最后在任一层取实单位列 $w$，拆成正负部。对 $X_{Pw}^a$ 的方差由两份非负窗界得 $O(s+\epsilon)$，故和任一主模式的协方差至多 $O(\sqrt{s+\epsilon})$。两个主模式组成的二维子空间中，合模式方差由 (5) 是 $1+O(\epsilon^2)$，差模式方差是 $O(s)$，二者由层交换正交。这证明 (1) 第二行。
