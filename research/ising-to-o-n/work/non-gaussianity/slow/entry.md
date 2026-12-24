# 首次入带以前的末图预测和当前图，去掉向外求和

**研究推导，待复核。** 三维最近邻铁磁零场球面，固定有限 $N\ge3$，采用[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。改进[无筛选首入带](return.md)。这里不对普通二点向外的幂次或射线和加条件。真实末图的条件磁矩有任意幂尾，回到当前图需另付一项远近二点的费用。

## 结论

采用[跨盒桥和单侧条件](return.md#跨盒桥和单侧条件)的普通磁窗单位。取非负光滑紧支的 $R$ 级外窗 $w,v$，支在 $x_1<-2R$ 和 $x_1>2R$，分别在固定倍数 $R$ 的盒中。假设
$$
     V(w,v)\gtrsim 1,\qquad
          \sum w+\sum v\lesssim\sqrt{R^3/X_R^{\rm sum}},
     \qquad
          \|w\|_\infty+\|v\|_\infty\lesssim 1/\sqrt{R^3 X_R^{\rm sum}} .
$$
这里 $X_R^{\rm sum}$ 是普通二点的盒和，$V$ 是 $z=s^1+\mathrm i s^2$ 的二点，等于 $X=\sqrt2s^1$ 的二点。用固定光滑母窗，特别是 $v$ 的各阶母窗导数也有上述高度界。由[外窗的选取](return.md#跨盒桥和单侧条件)，W 下可用宽二荷纪录的外尺度。

记 $\mathbb P$ 为从 $w$ 到 $v$ 的普通桥概率，含真实时间。$f$ 是支在 $|x_1|\le s$ 内一个 $s$ 盒的任意非负窗，按 $V(f,f)=1$ 归一，$1\le4s\le L\le R$。$q_*$ 为真实末图，$q_\tau$ 为截至 $\tau$ 已经扣量的当前图，$\mathcal F_\tau$ 只读至此的前缀，不读真实终点。时间范围为首次到达 $x_1=-L$ 的步子以前，含首达入步。令 $m_{2k}(f)=\langle X_f^{2k}\rangle$。对任意固定 $\epsilon>0$、$k\ge1$ 和 $M<\infty$，
$$
  \boxed{\quad
   \mathbb P\left\{\sup_\tau
     \left|\mathbb E_{\mathbb P}
       [\langle X_f^{2k}\rangle_{q_*}\mid\mathcal F_\tau]
                               -m_{2k}(f)\right|>\epsilon\right\}
                  \lesssim_{\epsilon,k,M}(s/L)^M .
          \quad}                                                    \tag{1}
$$
不需 W。若另知 $m_4(f)\to3$，则在此列充分远处，对 $0<\eta<1/2$ 有
$$
  \boxed{\quad
   \mathbb P\left\{\sup_\tau
       \left|\langle X_f^{2k}\rangle_{q_\tau}-(2k-1)!!\right|
                                                        >\epsilon\right\}
       \lesssim_{\epsilon,k,M,\eta}
       (s/L)^M+
        \begin{cases}
             s/R,&N=3,4,\\
             (s/R)^{1/2-\eta},&N\ge5 .
        \end{cases}
          \quad}                                                    \tag{2}
$$
没有要求初始四阶亏损的收敛速度。第一个上确界也可读作条件期望鞅在首达时刻的极大值，第二个上确界针对当前图本身。估计在热力学极限上极限意义下使用，固定 $R,s,L$ 后可先取充分大的偶周期盒。

## 留住终点窗的高阶平移

取 $Y=\sqrt2s^3$ 与 $z$ 正交，置 $D=Y_f^{2k}-m_{2k}(f)$。把 $\tau_m$ 暂用作沿 $+e_1$ 平移 $m$ 层。用[只沿一轴消矩](half.md#只沿一轴消矩)的整数平移 $m_j\in[\ell,2\ell]$ 和实权 $a_j$，其中 $\ell=\lfloor\sqrt{sL}\rfloor$，有
$$
       \sum_j a_j m_j^p=\mathbf1_{\{p=0\}}\ (0\le p<h),
         \qquad \sum_j |a_j|\le C_h .
$$
$h$ 为可任取的固定正整数。只须处理 $L/s$ 足够大。记 $D'=\sum_j a_j\tau_{m_j}D$。对位于 $x_1=-L+2$ 的真整层和其左半空间 $\mathcal H$，
$$
  \left\|\mathbb E[(D-D')\bar z_v\mid\mathcal H]\right\|_2
                 \lesssim_{k,h}(s/L)^{h/2}.                        \tag{3}
$$

事实上在 $x_1=-s$ 处取反射内积，再沿法向用正自伴收缩 $T$ 传到左侧。平移时要保留终点窗。把每一项写成
$$
      (\tau_{m_j}D)\bar z_v
                        =\tau_{m_j}(D\bar z_{\tau_{-m_j}v}).
$$
在整词平移以前，按光滑母窗在法向作 Taylor 展开，
$$
      \tau_{-m_j}v=\sum_{p<h}(m_j/R)^p v_p
                                  +(m_j/R)^h r_j,\qquad v_0=v .
$$
$v_p,r_j$ 都在固定倍数 $R$ 的盒内及 $x_1>R$，绝对值的高度满足结论中所列上界，常数可依赖 $h$。故这些窗乘 $D$ 的反射范数有界，直接用真实二阶范数、Hölder 及[单窗高斯上界](../amplitude/tilt.md#一根外腿的高阶相对估计)即可。余项合计 $O_{h,k}((\ell/R)^h)$。对 $p<h$，整词平移现在只乘 $T^{m_j}$，需要控制的谱乘子为
$$
     e^{-(L-s-2)E}
       \left(\sum_j a_j (m_j/R)^p e^{-m_j E}-\mathbf1_{\{p=0\}}\right),
                     \qquad E\ge0 .
$$
把指数展到 $h-p-1$ 阶，消矩后上界为 $C_h(\ell/R)^p(\ell/L)^{h-p}$，得 (3)。特别不要求带内乘 $D$ 的算子范数有界于统一常数。

## 末图的条件期望

对任一所述停止规则和只读到此为止的 $|B|\le1$，用[未完端公式](../driven/prefix.md#每个未闭合端留一枚磁腿)得
$$
    V(w,v)\,\mathbb E_{\mathbb P}
       \big[B\langle D-D'\rangle_{q_*}\big]
                           = \langle U_B(D-D')\bar z_v\rangle .
$$
未发生停止时 $B$ 取零。$U_B$ 的左侧反射范数一致有界，见[首入带的前缀拼接](return.md#跨盒桥和单侧条件)，由总质量 $V(w,\theta w)\lesssim1$ 即可，$\theta$ 是所用整层的反射。因此右侧由 (3) 控制。

对 $D'$ 另用真实末图的正性。对任意有界非负 $H$，仅使用第三轴，
$$
    \mathbb E_{\mathbb P}\langle H(Y)\rangle_{q_*}
                  =\frac{\langle z_w\bar z_v H(Y)\rangle}{V(w,v)}
                  \lesssim \langle H(Y)^2\rangle^{1/2}.
$$
前式由两枚平面腿只能互连，先对多项式，再在固定有限图上逼近。末式为 Cauchy。故对 $H=(|D'|-\epsilon/2)_+$，由[稀疏经验矩](half.md#稀疏性)有
$$
    \mathbb E_{\mathbb P}\langle (|D'|-\epsilon/2)_+\rangle_{q_*}
                                       \lesssim_{k,h,\epsilon,M} (s/L)^M .
$$
此处稀疏性中的 $k$ 是所用的小组数，与本页的矩阶无关。

取条件偏差首次超过 $\epsilon$ 的停止，在该事件上 $B$ 取偏差的符号。$D'$ 对此事件的贡献至多为 $\epsilon/2$ 乘其概率，再加上式的尾。结合 (3)，取 $h\ge2M$ 即得 (1)。可以先只看有限个到达步及有限个停留内的网格点，并作充分大的已读范围截断。穿过网格点且此次停留未结束时平移相应时间变量，未完端仍在当前点，用过的邻边最多多一层。固定几何取足够大周期时，(3) 左边仅用两张周期整层，平方等于相应的镜像真矩，故估计仍成立，允许固定余量。按[跨盒桥的六面估计](../twoplane/cut.md#总代价)可把先走到周期对面的路径概率压到任意小。放开截断和网格见[首入带的结论](return.md#当前图的结论)。

## 转到同轴两腿

在某一前缀，$u$ 为活动点，取
$$
    A_j=\frac{\langle X_uX_v X_f^{2j}\rangle_{q_\tau}}
                    {V_{q_\tau}(u,v)},\qquad
    B_j=\frac{\langle X_uX_v Y_f^{2j}\rangle_{q_\tau}}
                    {V_{q_\tau}(u,v)}.
$$
$B_j$ 正是 (1) 中的末图预测。$A_j-B_j$ 非负，其配对项是两端都接到 $f$ 上的情形。对任一停止规则，
$$
     \mathbb E_{\mathbb P}\big[\mathbf1_\tau(A_j-B_j)\big]
               \lesssim_j \frac{V(w,f)V(v,f)}{V(w,v)}\lesssim s/R . \tag{4}
$$
确实消去当前分母，按原路径把前缀拼在 $u$ 接往 $f$ 的桥以前。新桥从 $w$ 去 $f$，按同一停止规则至多恢复一次，因为前缀不读真实终点。去掉停止要求，所得各指定配对都包含于 $\langle z_w z_v z_f^{j-1}\bar z_f^{j+1}\rangle$，用[根式交换](../reconnect/exchange.md#结论)即得首步。末步用[窗总质量](half.md#稀疏性)与[轴值逐点比较](../../continuity/prediction.md#逐点的尺度比较)，每根远腿付 $C\sqrt{s/R}$。对第一个超差步用 (4)，可得 $A_1,A_2$ 偏离各自初值的极大概率至多 $C_{M,\epsilon}((s/L)^M+s/R)$。

## 两次交错

先取 $N=3,4$，固定当前图，略去下标。取 $s'=t^2/2$，考虑
$$
       P=\langle e^{tX_f}\rangle,\qquad
       Q=\frac{\langle X_u e^{tX_f}\rangle}{t V(u,f)},\qquad
       F=\frac{\langle X_u X_v e^{tX_f}\rangle}{V(u,v)} .
$$
把三份在 $s'$ 的负根绝对值倒数依次写作 $\lambda_i,\mu_i,\nu_i$，各自降序，缺位补零。由[两向交错](../../large-charge/uniformtilt.md#保留两侧的交错)有
$$
       \lambda_i\ge\mu_i\ge\lambda_{i+1},
       \qquad \nu_i\ge\mu_i\ge\nu_{i+1}.
$$
这里只沿同一非负实色加场，在磁源变量上先后沿 $u,v$ 偏导，原点重数为 $0,1,0$。两次比的对数导数论证与该文相同，用[球面荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，令每根实腿同时作用在两种荷源上。先在有限多项式上比较首根和根和，取限时各根平方和是一次系数的平方减去二次导数。一次系数差的上界也可在多项式上直接取得。若有零响应先加小正背景。

由[第一枚根的控制](../spur/lock.md#第一枚根不能单独消失)，
$$
     \sum_i\lambda_i^2\le82\sum_i\mu_i^2
             \le82\sum_i\nu_i^2=82(A_1^2-A_2/3).
$$
交错还给 $0\le P'(0)-Q'(0)\le\lambda_1$，$0\le F'(0)-Q'(0)\le\nu_1$。因此 $A_1,A_2$ 足够接近 $1,3$ 时，$P'(0)$ 接近一、$P$ 的根平方和足够小。在任意固定阶上，负根乘积展开遂使 $P$ 给出所需精度的高斯矩。初始 $m_4(f)\to3$，故由 (1)、(4) 得到 (2) 的第一种情形。

## 更高分量数

对任意 $N\ge3$ 用[反向估计 (1)–(2)](return.md#有限图的一次反向估计)。记 $a=V_{q_\tau}(u,f)/V_{q_\tau}(u,v)$，则对每个停止规则
$$
        \mathbb E_{\mathbb P}[\mathbf1_\tau a]\lesssim\sqrt{s/R},
     \qquad
        \mathbb E_{\mathbb P}[\mathbf1_\tau V_{q_\tau}(v,v)^p]
                                                    \lesssim_p1 .
$$
首步用换端，次步按[末图二点 (7)](return.md#当前图的结论)下控当前到 $v$ 后的末图条件方差均值，再用 Jensen、末图第三轴公式及 $v$ 窗的高斯矩界。因而对固定小 $c>0$，
$$
        \mathbb P\{\tau\text{ 发生},\
                a\sqrt{V_{q_\tau}(v,v)}>c\}
                  \lesssim_{c,p}(s/R)^{1/2-\eta}+(s/R)^{2p\eta} .
$$
在 $a\sqrt{V_{q_\tau}(v,v)}\le c$ 且 $A_1\le2$ 时，反向估计给 $V_{q_\tau}(f,f)\lesssim1$，其中的 $\rho\lesssim c$。因此 $\langle X_f^{2k}\rangle_{q_\tau}$ 与 $A_k$ 之差可任意小。对 (2) 的首次超差步，按 (1)、(4) 控制 $A_1,A_k$，先取 $c$ 小，再取 $p$ 充分大，即得 (2)。这里初始矩由 $m_4(f)\to3$ 及负根乘积趋于高斯矩。

所有估计均从无筛选跨盒桥出发。若另有一份质量至少为原桥 $p$ 倍的筛选，右侧还须除以 $p$。即使在第一种分量数下，(2) 的任意幂项在 $L/s$ 为固定大常数且 $p\to0$ 时仍未给出所需的相对比较。
