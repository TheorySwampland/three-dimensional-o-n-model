# 三个同号起端的后段返回占时消失

**研究推导，待复核。** 沿用[远盒前缀](prefix.md#试验)的三维最近邻、$N=3,4$、W、端点、两尺度假设及全部记号。$m_r=r^3 b_r$，$\alpha_0=1/\sqrt2$。用 $\alpha,\nu$ 也指在路径表后加入余图抽样的测度。$Y$ 是一根垂直于第一平面的实色。对平方半径表 $q$、实际坐标 $Y$、光滑紧支非负内窗 $w$ 写
$$
   D_Y(q;w)=\frac1{m_r}\sum_j w(j/r)
                          \left(\frac{Y_j^2}2-\frac{q_j}N\right),
   \quad L_{\rm ret}(w)=\frac1{m_r}\sum_j w(j/r)(q_{0,j}-q_{*,j}).
$$
末图上 $Y$ 含剩余半径，故 $D_Y(q_0;w)$ 是用同一末图坐标、按停止时半径定心的读数。

## 结论

先取热力学极限，再送格距，最后令远盒半径 $D\to\infty$。有
$$
                 \boxed{\quad\int L_{\rm ret}(w)\,d\nu\to0 .\quad}   \tag{1}
$$
不要求 $c_t/c_r$ 有正下界，分母仍是 $\nu$ 的 $b_r$。未声称不计任何时间的返回概率趋零。

## 一根附加普通腿与原臂改接

在给定前缀 $P$ 的 $q_0$ 图上，三个活动点 $a_j$ 朝向相同末端 $F$，$F=f$ 或 $W$。取 $U=[u]$，$u$ 非负光滑紧支，$D$ 充分大覆盖其支撑。添一对 $z_U,\bar z_U$。
定义 $R_F(P,U)$ 为下式中 $z_U$ **不配到** $\bar z_U$ 的那部分
$$
     \frac{\langle z_{a_1}z_{a_2}z_{a_3}\bar z_F^3 z_U\bar z_U
                     \rangle_{q_0}}{6 B_P(F)} .
$$
其余部分正是给定 $P$ 后的末图 $Y_U^2$ 期望。则
$$
        \limsup_r\int R_F(P,U)\,d\Pi_F
                               \lesssim_u D^{-1} .
                                                                    \tag{2}
$$
这里及下文 $\limsup_r$ 含热力学上极限。

证明时给四个正起端 $i,i,[p],U$ 和反端 $F,F,F,U$，求和所有编号接法，仍除以 $6b_r$ 并平均 $i$。读所有臂至初离 $rQ_D$ 或更早在 $U$ 终止。此时若第四正端接到 $F$，也必在终止前离盒。故在原三臂均已离盒的条件下，去掉第四端和反端 $U$ 不互接的限制，只保留**四臂均在终止前离盒**，得到 (2) 左侧的上界。所用拼接可以先读原三前缀再从 $U$ 读出第四臂，依[实际停留时间的剩余图公式](../traceaxis/active.md#普通链的绝对时间)不改变总权。

此四臂试验在前缀资料上仍有[原比较 (2)](prefix.md#前缀的比较)，只把 $F$ 换成三枚 $W$ 或三枚 $f$，保留第四枚反端 $U$。具体补记如下。

* 先固定 $i$，保留 $[p],U$ 为未读的正窗。去筛选的参考质量有正底。若 $u\ne0$，可将正、负 $u$ 和 $p$ 各缩到较小光滑子窗，使它们彼此、与 $i$ 有正比例间隙，用[分离磁链](../tensor/apply.md)读取，保持两枚 $u$ 互配的项已给正底。沿 $i/r$ 的任一收敛列可如此选择。若 $u=0$ 则 (2) 平凡。
* 读取正窗初点时只混合一枚正标签，读取到负 $U$ 的终止时同时删去正负各一枚，按[终止的混合](../replica/threeprefix.md#终止也能停止密度)仍可对跳前后质量作任意正组合，令三根其余反端取 $f+aW$ 后仍实根。故密度的三次方上界和停止越过的证明不变。在未终止时只留当前活动点及尚未用掉的负 $U$。一弱比较中的局部词反射范数仍为 $O_D(1)$，因只多出两个内普通窗和镜像，舍去限制后各臂仍由起点初离或终止唯一恢复。[普通窗的递推](../offdiagonal/window.md)允许它们重叠或覆盖 $i$。所以比较常数仍与 $D$ 无关。

在参考端将前两臂拼成一条普通桥带一次时间标记，其余两臂为普通桥。固定末端接法后，按[普通桥的布朗极限](../saturation/zero.md#牛顿平台)，任一臂先出盒后回到内 $U$ 只付 $O_u(1/D)$。其余三臂各付 $O(1)$，见[改末端式 (3)](prefix.md#在参考律改变末端)。这证明 (2)。

## 可转移的条件磁二点

对 $N=3,4$ 都将前两轴记作主动平面 $A$，余下 $n=N-2$ 轴为被动块 $B$。为了保留格条件，以下只给 $B$ 的合计平方半径，**不**给角度。以 $\mathcal R$ 记 $rQ_D$ 内所有
$$
                         b_j=\sum_{a\in B}(S_j^a)^2/2 .
$$
实际记录取自末图。在 $q_0$ 的真空球面图上，定义
$$
        C(P,\mathcal R;U)
              =\mathbb E_{q_0}\!\left[|z_U|^2\mid \mathcal R\right].
$$
另记 $C_*(P,\mathcal R;U)$ 为 $\Pi_F$ 下已给 $P,\mathcal R$ 时，在末图重抽得到的 $|z_U|^2$ 条件期望。这一项依赖 $F$，但 $C$ 不依赖。两者有
$$
       \limsup_r\int|C_*-C|\,d\Pi_F
                            \lesssim_u D^{-1}\qquad(F=f,W).
                                                                    \tag{3}
$$

确实在给定 $P$ 的 $q_0$ 真空图上，只用平面标签
$A_0=z_{a_1}z_{a_2}z_{a_3}\bar z_F^3$ 改权。与任一被动轴的内坐标记录同时读取时，该平面期望恰产生给定 $P$ 的末图记录律，因主动标签不能接上被动腿。先对记录的多项式用实配对，再用紧空间逼近。由此有
$$
       C \le
       \frac{\mathbb E_{q_0}[A_0|z_U|^2\mid\mathcal R]}
            {\mathbb E_{q_0}[A_0\mid\mathcal R]}
            = C_* + R_F(P,\mathcal R;U) ,
$$
其中 $R_F(P,\mathcal R;U)\ge0$ 的条件均值是 $R_F(P,U)$。分解仍由配对给出。为证不等式，先固定全部振幅，主动平面两个实部余弦词由圆周 Ginibre 正关联。复指数乘积本身也需留意虚部。这里两个词之一为 $|z_U|^2$，它已是纯实的余弦正组合，另一词取实部不改变积分。再用给定部分振幅后的两块格条件，两个平面词的条件均值都随被动平方半径递减，得所需比较。

在 $q_0$ 真空下 $C$ 和 $\mathbb E[A_0\mid\mathcal R]$ 也都随 $\mathcal R$ 递减，由同一格条件的边缘单调性。故
$$
 \begin{aligned}
     \mathbb E_F[C\mid P]
         &\ge V_{q_0}(U,U)\\
         &\ge \mathbb E_F[Y_U^2\mid P]
          =\mathbb E_F[C_*\mid P] .
 \end{aligned}
$$
第二行是被动磁矩的反向振幅比较，末步用末图旋转。于是条件差的绝对均值至多 $2R_F(P,U)$。结合 (2) 即得 (3)。

同样置 $C_B(P,\mathcal R;U)=\mathbb E_{q_0}[Y_U^2\mid\mathcal R]$，
$C_{B,*}=\mathbb E_F[Y_U^2\mid P,\mathcal R]$。负关联现在直接给 $C_{B,*}\le C_B$，且
$$
   0\le \mathbb E_F[C_B-C_{B,*}\mid P]
       \le V_{q_0}(U,U)-\mathbb E_F[C_*\mid P]\le R_F(P,U).
$$
第一步利用给定全部或部分振幅时主动标签和被动磁平方的反向单调性，第二步利用 $C_B$ 随 $\mathcal R$ 递增和上面的夹逼。因此 (3) 也适用于被动色。

## 保留被动记录的比较

对原试验在 $P$ 后加读 $rQ_D$ 内末图被动块所有实际坐标，仍有
$$
             \|(\nu|_{P,B}-C_0\alpha|_{P,B})_+\|=o_D(1)
                                                                    \tag{4}
$$
且 $C_0$ 与 $D$ 无关。确实按[三条前缀](../replica/threeprefix.md#终止也能停止密度)用带独立布朗噪声的连续观测，剩余质量插入被动块实向量场及非正的被动块平方项。
故[球面独立荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)仍给三次方上界。反射平方在未读到的主动平面上取配对后，被动块的两份有界筛选可一起舍去，故一弱比较也不变。

取光滑非负紧支对称的近似单位 $\eta_\epsilon$，在 $x$ 处平移为 $\eta_{\epsilon,x}$，$U_x=[\eta_{\epsilon,x}]$。定义
$$
 \begin{aligned}
    D_B^0&=\frac1n\sum_{a\in B}D_{S^a}(q_0;w),\qquad
    D_B^*=\frac1n\sum_{a\in B}D_{S^a}(q_*;w),\\
    Q_\epsilon^0&=
      \frac{\alpha_0}{N}\int w(x)\left[
            C_B(P,\mathcal R;U_x)-
                                    C(P,\mathcal R;U_x)\right]\,dx .
 \end{aligned}
$$
记 $Q_\epsilon^*$ 为将 $C_B$ 换成末图实际 $\frac1n\sum_{a\in B}(S^a_{U_x})^2$、$C$ 换成末图实际 $|z_{U_x}|^2$ 的式子。系数 $\alpha_0/N$ 来自
$\frac1{2n}\sum_{a\in B}(S^a)^2-\frac1{2N}\sum_{a=1}^N(S^a)^2
=\frac1N(\frac1n\sum_{a\in B}(S^a)^2-|z|^2)$。
$D_B^0$ 和 $Q_\epsilon^0$ 都只需 $P,\mathcal R$。

在 $\alpha$ 下有
$$
 \lim_{\epsilon\downarrow0}\limsup_{D}\limsup_r
             \int |D_B^0-Q_\epsilon^0|\,d\alpha=0 .
                                                                    \tag{5}
$$
确实 $D_B^*=D_B^0+L_{\rm ret}(w)/N$。参考端后续的占用在取格距极限后均值是 $O_w(D^{-1})$，按三条布朗臂出盒后返回紧支窗的 Green 势积分即可。对 $D_B^*-Q_\epsilon^*$ 用[余图平方逼近 (2)](../reconnect/spare.md#余图中的二次投影)，即把三臂拼回两条普通桥，带一次 $v$ 时间，按各轴差作线性组合。其一次绝对误差的格距上极限至多为 $C e_\epsilon$，其中 $e_\epsilon\to0$ 与 $D$ 无关。向 $P,\mathcal R$ 取条件期望，用 $D_B^0$ 已经可测和 (3) 的两种版本，得到 (5)。对 $x$ 积分时固定 $\epsilon$，$U_x$ 可用共同光滑非负大窗控制，(2) 的交叉项只用正系数，故取共同常数即可。

## 转移时的一致可积

固定 $D,\epsilon$ 先在 (4) 转移 $(|D_B^0-Q_\epsilon^0|\wedge M)$。在 $\nu$ 下去掉截断所需的界如下。

首先
$$
                 \limsup_r \int |D_B^0|^2\,d\nu\le C_w
                                                                    \tag{6}
$$
与 $D$ 无关。确实令主动平面上的
$D=(2m_r)^{-1}\sum_j w(j/r)[(S_j^1)^2-(S_j^2)^2]$，此处暂以这个字母表示张量。在
$$
     \sum_i\frac{v(i/r)}{6r^3b_r}
            \langle z_i^2 z_{[p]}\bar z_W^3 D^2\rangle
$$
中，把 $D$ 写成 $z^2,\bar z^2$ 的正组合，因此全部指定配对权非负。保留两次标记都在余图的项，得到
$\int\langle D(q_*)^2\rangle_{q_*}\,d\nu$。再保留两次都在同一条原臂上的项，各给相应整臂 $w$ 时间的平方积分，因平面上 $\operatorname{diag}(1,-1)^2=I$，见[实色时间切口](../tensor/cut.md#原格点恒等式)。原式由[多枚二荷的同号远端界](../arrival/remote.md#任意固定数目的同号远腿)有界。余图按旋转可读任意两轴的平方差，三个整臂时间上控 $L_{\rm ret}$，故得 (6)。

其次固定 $\epsilon$，$Q_\epsilon^0$ 与
$\mathbb E_\nu[Q_\epsilon^*\mid P,\mathcal R]$ 的一次绝对误差上极限是 $O_\epsilon(D^{-1})$，由 (3)。末项二阶矩由末图[整体磁矩 (8)](prefix.md#整体末图磁矩)与磁窗的共同包络控制，为 $O_\epsilon(1)$。于是 (4)、(5)、(6) 给
$$
  \lim_{\epsilon\downarrow0}\limsup_D\limsup_r
             \int |D_B^0-Q_\epsilon^0|\,d\nu=0 .
$$
更确切地，取格距上极限后，截断尾的代价至多为
$O_\epsilon(M^{-1}+D^{-1})$，先送 $M$ 再送 $D$。由旋转，
$\int Q_\epsilon^*\,d\nu=\int D_B^*\,d\nu=0$。因此 $\int D_B^0\,d\nu\to0$，也就是 (1)。
