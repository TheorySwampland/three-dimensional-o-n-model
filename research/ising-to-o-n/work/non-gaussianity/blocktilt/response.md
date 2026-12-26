# 一条源桥的交量增量在横向磁场上的投影

**研究推导，待复核。** 采用[独立分色](thin.md)的三维最近邻球面、偶周期选态、固定有限 $N\ge3$、W 和可积二荷纪录。先取热力学极限、格距极限，最后送 $t\to\infty$。只在 $X$ 轴加 $tX_f$，$0\le f\in C_c^\infty$，$G(f,f)=1$，$p=G*f$。$Y$ 为未加场的横轴。$G$ 允许任意正 Yukawa 混合。下文用 $K_0=K-2\alpha^2G^2$ 表余核。

## 交量的尺度

按[指定一条有源端桥](ghost.md#按一对源腿选出桥)的未归一实验，令 $L$ 为所选桥的定标占用。将该桥放回 $X$ 外点簇时，$Y$ 轴的全部无场 FK 簇不变，记为 $D$。对光滑紧支实窗 $w$，用[相应的交量增量](thin.md#结论) $b_D(w)$。给各 $D$ 独立均匀号 $\sigma_D$，使其同时给出实际横磁场 $Y$。令
$$
                B_t(w)=t\sum_D \sigma_D b_D(w) .
$$
这是只平均 $X$ 簇号，却保留全部横轴符号的同点交量变化乘 $t$。用非负光滑紧支近似单位 $\eta_{\delta,x}$，置
$$
              A_\delta(w)=\int \frac{w(x)}{p(x)}
                                       Y(\eta_{\delta,x})\,dL(x).
$$
$A_\delta$ 也可先对各固定 $\delta$ 作有限和逼近。令
$$
      B_*(w)^2=
            \limsup_{t\to\infty}\limsup_R
                       t^2\mathbb E\sum_D b_D(w)^2 .
$$
有
$$
 \boxed{\begin{aligned}
     2\alpha^2(w,w)_{G^2}
          &\le\liminf_{t\to\infty}\liminf_R
                            t^2\mathbb E\sum_D b_D(w)^2 ,\\
     \lim_{\delta\downarrow0}\limsup_{t\to\infty}\limsup_R
                \mathbb E |B_t(w)-A_\delta(w)|^2
          &=B_*(w)^2-2\alpha^2(w,w)_{G^2}\\
          &\le C (|w|,|w|)_K^{1/3}
                                (|w|,|w|)_{K_0}^{2/3}.
 \end{aligned}}                                                      \tag{1}
$$
特别若 $K_0=0$，则同点交量增量在 $t^{-1}$ 尺度上恰由磁场在参考占用处的积分给出。下界不要求余核消失。

## 横磁与一枚时间标记

在完整图上令 $m$ 为 $X$ 源桥数，占用依次为 $L_i$。记
$$
     J=D_{XY+YX}(w)-\alpha tY(pw),\qquad
            V=D_{XX-YY}(v)
$$
其中 $v$ 为任意实光滑紧支窗。加上标 $+,-$ 分别表示整图和只扣所选桥的图。$J^+-J^-$ 按两图各自的 $X$ 簇号平均，就得到 $B_t(w)/t$。对任意实光滑紧支 $h$，
$$
 \mathbb E[B_t(w) Y(h)L(v)]
     =\frac2t\,\mathbb E_{\rm all}
          \left[JY(h)\sum_{i=1}^m L_i(v)\right]
                -t\mathbb E[J^-Y(h)L(v)] .                          \tag{2}
$$
$\mathbb E_{\rm all}$ 表未按源腿数重权的整图展开，包括吸收全部路径以后的 FK 符号。两份 $Y$ 读数使用同一组号。公式正是[选桥计数](ghost.md#按一对源腿选出桥)乘回 $\sum L_i$。

右端第二项在每个固定 $t$ 下趋零，由[余图与给定占用](append.md#带磁腿及整份联合律)及磁指数换权。因为余图的 $J^-$ 与 $Y(h)$ 的乘积均值为零。在首项中从 $X$ 振幅扣掉全部 $m$ 条路径，给余表的相应张量记作 $V_0$，则
$$
                         \sum_i L_i(v)=V-V_0 .
$$
该项逐点成立，不涉及 $X$ 的簇号。$V_0$ 具有与 $t$ 无关的二阶矩上极限。确实将这批源桥全部改给第三轴，余下的两根轴处于第三轴带场的完整图内，$V_0$ 不变，见[分色的边缘](thin.md#让任意一批源桥改作第三色)。$JY(h)$ 的二阶矩也有与 $t$ 无关的上极限。故 $V_0$ 项只付 $O(1/t)$。$V$ 项直接用整图的高斯平移。常数项乘 $\mathbb E_{\rm all} JY(h)$ 的格距极限为零，零场的中心量乘积只付 $O(1/t)$，一次平移项给
$$
 \lim_{t\to\infty}\lim_R \mathbb E[B_t(w)Y(h)L(v)]
         = 2\alpha^2\int w(x)(G*h)(x)\, G*(p v)(x)\,dx .              \tag{3}
$$
若中间未指定共同聚点，内层极限读作与右端之差的上极限随后趋零。

在给定桥测度的格距极限，$Y$ 与 $L$ 独立，分别为原高斯和参考桥占用。参考桥的两点占用密度为
$$
      \mathbb E L(dx)L(dy)
          =2\alpha^2 p(x) G(x-y)p(y)\,dxdy .
$$
因此 (3) 右端就是用 $A_\delta$ 代替 $B_t$ 后再送 $\delta\downarrow0$ 的结果。并且 $A_\delta$ 在该极限二阶收敛，极限平方范数为 $2\alpha^2(w,w)_{G^2}$。这是两点占用公式乘磁二点，用 $G$ 局部平方可积、卷积逼近的局部二阶收敛即可。对固定 $\delta$，$A_\delta$ 可由有限个 $Y(h)L(v)$ 的和逼近于二阶范数，先在格点用固定光滑核的有限张量积逼近，误差由同一联合矩的极限控制。例如将 $x$ 网格化并用光滑单位分拆，横磁测试误差的上确界和所需有限阶导数趋零，用紧盒内磁窗的 Fourier 展开和占用高矩控制。由[平方误差率 (1)](thin.md#结论)，$B_t$ 在此极限次序中二阶有界。故 (3) 给出 (1) 的下界和中间等式。

## 独立抽签后先扣掉磁投影

在未重权的全部 $m$ 条源桥上作[两种抽签](thin.md#一起处理补开的源边)，源桥入选指示 $\epsilon_i$ 独立，均值 $\lambda\in(0,1)$，外点补开计数的保留率为 $\sqrt\lambda$。记 $t'=t\sqrt\lambda$，则 $X$ 场变成 $t'X_f$，多出的场在第三轴。用 $F_D$ 表每个 $Y$ 簇与新 $X$ 外点簇的交量，用
$$
     b_{i,D}(\lambda)
          =\mathbb E_{S,B}[F_D\mid\epsilon_i=1]
                       -\mathbb E_{S,B}[F_D\mid\epsilon_i=0]
$$
表只对两种抽签计算的平均增量。记 $b_{i,D}(1)$ 为全部选中时只删去第 $i$ 条的差，和用于 $B_t$ 的单桥增量相同。另写
$$
        a_{i,D,\delta}
              =\int \frac{w(x)}{p(x)}
                            c_D^Y(\eta_{\delta,x})\,dL_i(x) ,
$$
$c_D^Y$ 是该簇的磁量，故 $\sum_D\sigma_D a_{i,D,\delta}$ 就是第 $i$ 条的 $A_\delta$。

在场改为 $t'$ 的新图上，有
$$
 \lim_{\delta\downarrow0}\limsup_{t\to\infty}\limsup_R
 \mathbb E_{\rm all,S,B}
    \sum_{i,D}\lambda(1-\lambda)
       \left| b_{i,D}(\lambda)
                  -\frac{a_{i,D,\delta}}{t\sqrt\lambda}\right|^2
                           \le \tfrac12 (w,w)_{K_0}.                 \tag{4}
$$
为证，对固定磁窗 $l$，由 $XX-YY$ 的总量，有
$$
       X(l)-t'\int pl
             =\frac1{\alpha t'}
                   \left[\sum_i \epsilon_i L_i(l/p)
                            -\frac{\alpha(t')^2}2\int pl\right]
                           +O_{L^j}(1/t')
$$
于每个固定平均范数。因为新表 $D_{XX-YY}(l/p)$ 减去底表张量就是所选占用之和。底表和新表各自扣掉确定项及一次磁平移后的剩余有全部固定矩的统一上极限，同 (2) 的证明。

对有限张量积逼近，代入
$$
              \alpha\int w(x)[X(x)-t'p(x)]Y(\eta_{\delta,x})\,dx .
$$
这里第一轴以分布与测试配对，格点时按磁窗单位求和。保持 $\delta$ 固定，上式与
$$
       \frac1{t'}\sum_{i,D}\epsilon_i\sigma_D a_{i,D,\delta}
                 -\frac{\alpha t'}2
                             \int w(x)p(x)Y(\eta_{\delta,x})\,dx
$$
之差在先格距后大场时二阶趋零。可先固定有限张量积，最后利用固定平滑核作逼近。说明不损失大场一致性。左侧只读中心磁场，格距后误差由原高斯积分控制。右侧相应误差在每个固定 $t$ 的格距极限中可按 $Y$ 与全部源桥独立计算。确实给定桥数时用[已走路径后的磁律](../saturation/center.md#结论)，底图的 $Y$ 轴绝对值及开边在放回各条源桥时不变。桥数截尾可用选择互异的一、两条源桥的公式，乘总桥数的任意固定幂时按再多指定有限条桥计数。所得极限为 Poisson 数目的独立参考占用，均值桥数 $(t')^2/2$，一次、二次占用公式给去均值并除以 $t'$ 后的误差与 $t$ 无关。

新图的 $D_{XY+YX}(w)-\alpha t'Y(pw)$ 再扣上式，在三次极限中的平方范数恰为 $(w,w)_{K_0}/2$。因为先固定 $\delta$，由磁平移、全色联合律及上述逼近，最后送 $\delta\downarrow0$ 就是减去中心磁场的混色 Wick 积。现在仅平均 $X$ 自由簇号，保留 $Y$ 全部簇号。投影到正交族
$$
                  \frac{\epsilon_i-\lambda}{\sqrt{\lambda(1-\lambda)}}
                                  \sigma_D
$$
就得到 (4)。具体地，底图、各条普通桥、所有补开标记及完整计数给定后，$Y$ 各簇号独立均匀，与抽签独立。投影的系数正是 (4) 中差乘 $\sqrt{\lambda(1-\lambda)}$。使用有限张量积逼近时，投影误差由未投影的二阶误差上控，故可再送逼近误差到零。

## 回到全取时的单桥增量

先设 $w\ge0$。从[覆盖函数 (3)](thin.md#一起处理补开的源边)可知 $b_{i,D}(\lambda)$ 是各项 $(1-\lambda)^a(1-\sqrt\lambda)^b$ 的非负线性组合，$a,b$ 为非负整数。确实只保留编号集含 $i$ 的各项，其它编号和补开计数必须全未选。$b_{i,D}(1)$ 正是常数项。故对 $1/2\le\lambda<1$，
$$
      0\le b_{i,D}(\lambda)-b_{i,D}(1)
              \le C(1-\lambda)b_{i,D}(1/2).
$$
对有号 $w$，左边改取差的模，右边用 $|w|$。由[一级投影](thin.md#一级投影)在 $\lambda=1/2$ 的界，
$$
       \limsup_R\mathbb E_{\rm all}
                \sum_{i,D} b_{i,D}(1/2;|w|)^2
                          \le 2 (|w|,|w|)_K .
$$
且按 (2) 的选桥规范和 $A_\delta$ 的二阶极限，
$$
      \lim_{\delta\downarrow0}\limsup_{t\to\infty}\limsup_R
        \frac1{t^2}\mathbb E_{\rm all}
                 \sum_{i,D}a_{i,D,\delta}^2
                                      =\alpha^2(w,w)_{G^2}.
$$
在 (4) 的差中，把 $\lambda$ 换到一，以上两式控制替换代价。再用选桥公式及符号正交，
$$
  \begin{aligned}
       \mathbb E|B_t(w)-A_\delta(w)|^2
               &=2\mathbb E_{\rm all}
                      \sum_{i,D}|b_{i,D}(1)-a_{i,D,\delta}/t|^2,\\
   \lim_{\delta\downarrow0}\limsup_{t\to\infty}\limsup_R
         \mathbb E|B_t(w)-A_\delta(w)|^2
               &\le C\left[
                      \frac{(w,w)_{K_0}}{1-\lambda}
                          +(1-\lambda)^2(|w|,|w|)_K\right].
  \end{aligned}
$$
取 $1-\lambda$ 为 $1/2$ 与 $[(|w|,|w|)_{K_0}/(|w|,|w|)_K]^{1/3}$ 的较小者，分子为零时送 $\lambda\uparrow1$。这就得到 (1)。该估计仍留有一般余核造成的误差，未作 $K_0=0$ 的无条件推论。
