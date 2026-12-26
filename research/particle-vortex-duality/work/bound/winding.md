# 一条普通桥在固定方片的反复穿越

**原格推导，待复核。** 下面给[轴上集中](tube.md)另一个必要条件。用原格**一份**磁桥的带方向步列，不用真空闭圈。只在固定倍率上比较分离磁轴值，允许 $X_R/(R^3g(R))$ 无界。因此也可在磁场按盒单位只见白噪声的列上检验。

## 约定与结论

三维最近邻零场 XY 在 $\beta_\chi$ 的全格自由态。坐标为 $(t,u)$，$t$ 一维、$u$ 二维。令 $R\to\infty$ 取整数，$g(l)$ 为磁点积轴值，$N(l)=-\langle j_0(0)j_0(le_0)\rangle$。假定对每个固定 $d>0$，
$$
           g(\lfloor dR\rfloor)\asymp_d g(R),\qquad
                      R^4 N(\lfloor dR\rfloor)\to0.                  \tag{1}
$$
对格点 $x,y$，令 $\mathbb P_{xy}$ 是从 $x$ 到 $y$ 的[普通开迹](../../../ising-to-o-n/work/switch/visit/ordinary.md)按点积二点 $G(x-y)$ 归一的概率。记 $\gamma$ 为整条有序步列，包括重复经过的边。对实边表 $A$，沿 $\gamma$ 走正向边加 $A_e$，逆向减 $A_e$，所得线积分记为 $L(A)$。对时间零层到第一层之间的穿面键，若 $u\in S$ 取系数一，其余全取零，读数记作 $L(S)$。固定使用一张方片
$$
                    Q=[0,R)^2\cap\mathbb Z^2 .
$$

在 (1) 下有以下三种后果。

* 对任意整数 $2R\le n,m\le3R$，同投影两端有
  $$
         \inf_{n,m}\frac1{R^2}
           \sum_{|u|_\infty\le R}
                \mathbb E_{(-n,u),(m,u)} |L(Q)|^3
                                \longrightarrow\infty .             \tag{2}
  $$
  独立取两个投影时有
  $$
         \inf_{n,m}\frac1{R^4}
            \sum_{|u|_\infty,|v|_\infty\le R}
                   \mathbb E_{(-n,u),(m,v)} |L(Q)|^5
                                \longrightarrow\infty .             \tag{3}
  $$
  所以也可在负、正两个体积盒中独立抽磁端。只需沿列有 (2) 或 (3) 的一个有界子列，就能否定 (1) 的流条件。
* 固定 $x=(-2R,0)$，$y=(2R,0)$。在同一道时间缝上把方片改为横窗 $\varphi(u/R)$。对任意 $p>1$ 及 $0<\alpha<1-1/p$，有**一个固定的** $C^{0,\alpha}$ 紧支实窗使 $p$ 阶绝对矩的上极限为无穷。
* 同一对端点也可把缝改成**固定体积窗**，在每条法向键 $(t,u)\to(t+1,u)$ 取系数 $R^{-1}\psi((t+1/2)/R)\varphi(u/R)$。取定非负 $\psi\in C_c^\infty(-1,1)$、$\int\psi=1$。每个 $p>1$ 都有一个固定连续紧支 $\varphi$ 使 $p$ 阶绝对矩的上极限为无穷。它可有任意预定的对数连续模 $C/\log^\alpha(2+1/r)$，$0<\alpha<1-1/p$。

最后两项包括 $p=2$，无需在方差中给同一格点的真空圈计费。它们不保证对一个固定的全光滑体积窗也发散。

## 小盒内的通量与实际命中

设 $x=(-n,u),y=(m,v)$，$2R\le n,m\le3R$。取 $0<\delta<1/64$ 固定，$h=\lfloor\delta R\rfloor$。先限 $u,v$ 都在 $[h/4,h/3]^2$。有
$$
     \mathbb E_{xy}L([0,h)^2)=1-o_R(1),\qquad
     \mathbb P_{xy}\{\gamma\text{ 在缝上经过 }[0,h)^2\}\le C\delta .  \tag{4}
$$
所有 $o_R(1)$ 在指定磁端中一致，但允许依赖 $\delta$。

第一式用[一条开迹的角流](../thermal/transport.md#只对一对端点估矩)。条件于开迹时其余闭圈反向相消，故逐键有
$\mathbb E_{xy}L(A)=\mathbb E_{x-y}(n_{\rm flow},A)$，取[净流出号](../current/port.md#结论)。有限盒这一式是有向配对的恒等式。其步列边缘就是普通实向量配对的开迹律，因为去掉场腿后沿开迹每步付 $\beta_\chi/2$，每次到达的剩余半径按同一配对阶乘拆分，余途用相同削弱图。可用[步列耗尽](../thermal/window.md)及固定边有源重数矩传到自由态。具体地，固定端点时，出大盒的质量受六个远面命中控制，在固定盒内极长的步列须有一条边很多次访问，按固定源的阶乘尾消去。以下只在固定 $R$ 时作这一步。

用光滑平顶窗 $0\le\lambda\le1$，在 $[1/4,1/3]^2$ 的一个固定邻域等于一，支在 $(0,1)^2$，取两个一维平顶窗的乘积。转角势取
$$
              \mathbf1_{\{-4R\le t\le0\}}\lambda(u/h).
$$
两端势差为一。除正侧盖以外，其余键按法向分开，能以一张坐标面与两磁点相隔 $c\delta R$。按[单键反射估计 (8)](visit.md#用一对磁点的-ward-估计远端口)，五片权绝对和 $O(\delta R^2)$，其净流期望总贡献绝对值至多
$$
        C\delta R^2 \sqrt{N(\lfloor c\delta R\rfloor)}
                     \frac{g(\lfloor c\delta R\rfloor)}{G(x-y)}
                              =o_R(1).
$$
分母至少 $g(7R)$。正侧盖故读到 $1-o_R(1)$。按[逐面正号和总量 (1)–(2)](../current/port.md#结论)，取期望后该面各正键非负、总和为一。把正盖改成整个小方片即得第一式。

第二式用[普通桥小盒命中 (1)](../../../ising-to-o-n/work/non-gaussianity/transport/box.md#由最大相关界控制普通桥的小盒命中)。穿过小方片必进入半径 $h+1$ 的一个格盒，距两端至少 $R$。故概率至多
$$
                    C\frac{h+2}R\frac{g(\lfloor R/2\rfloor)}{G(x-y)}
                         \le C'\delta .
$$
这里及下文对固定 $\delta$ 只取充分大的 $R$。同一概率界也可用在缝上任一横移后的小方片，常数不变。

## 保留同一张大方片

令 $e_1,e_2$ 为横坐标的单位向量，取
$$
     D=L(Q)-L(Q+h e_1)-L(Q+h e_2)+L(Q+h e_1+h e_2).
$$
在每个坐标上作指标函数差，只剩 $[0,h)$ 减 $[R,R+h)$。故 $D$ 只读四张边长 $h$ 的小角片。由 (4)，原点角片已取走整层 $1-o_R(1)$ 的通量，其余三片合计至多 $o_R(1)$。于是
$$
     \mathbb E_{xy}D=1-o_R(1),\qquad
                 \mathbb P_{xy}(|D|>0)\le C\delta .
$$
对任意 $p>1$ 用 Hölder，
$$
     \sum_{a\in\{0,h\}^2}
               \mathbb E_{x-(0,a),\,y-(0,a)} |L(Q)|^p
          \ \ge\ 4^{1-p}\mathbb E_{xy}|D|^p
          \ \ge\ c_p\delta^{1-p}.                                   \tag{5}
$$
第一步用全格平移不变性。每一项都回到同一固定方片，只有磁端平移。

让 $u=v$ 在 $[h/4,h/3]^2$ 内求和，再除 $R^2$，(5) 右边给 $c'_p\delta^{3-p}$。改让 $u,v$ 独立在该小方块内求和，再除 $R^4$，右边给 $c''_p\delta^{5-p}$。左边所有平移后的位置均在横向环带
$$
                 \delta R/8\le |u-a|_\infty, |v-a|_\infty\le\delta R .
$$
每个位置的计数至多四次。先取任意多但固定的 $\delta_j=16^{-j}$，$j\ge2$，这些环带互离，故可逐项相加。分别取 $p=3,5$，每个环带给一致正常数。先令 $R\to\infty$，再让所用环带数趋于无穷，得到 (2)、(3)。

## 固定横窗的检验

现在固定 $x=(-2R,0),y=(2R,0)$。取光滑横窗 $0\le\lambda\le1$，在原点附近为一，支在横向单位方块内部，仍为两枚一维平顶窗的乘积。取 $\varphi_\delta(u)=\lambda(u/\delta)$。与 (4) 完全相同的转角势给
$$
  \mathbb E_{xy}L(\varphi_\delta)=1-o_R(1),\qquad
  \mathbb E_{xy}|L(\varphi_\delta)|^p\ge c_p\delta^{1-p}
$$
于一道时间缝。$\|\varphi_\delta\|_{C^{0,\alpha}}\le C\delta^{-\alpha}$。故由支在固定横向闭方块内的实 $C^{0,\alpha}$ 空间到 $L^p(\mathbb P_{xy})$ 的线性算子 $\varphi\mapsto L(\varphi)$ 范数上极限为无穷，只要 $\alpha<1-1/p$。每个固定 $R$ 只需有限多个横向取值及有限边的步数矩，算子有界。由一致有界原理即得一枚固定窗。各 $R$ 的目标空间可以不同，直接用闭集 $\{\varphi:\sup_R\|L(\varphi)\|_p\le n\}$ 的 Baire 论证即可。

对体积窗，先把上面正侧盖移至每个 $-R\le t\le R$，正负磁端仍各有固定比例空隙。乘 $R^{-1}\psi((t+1/2)/R)$ 加权相加，第一矩仍为 $1-o_R(1)$。非零读数则要求步列访问长轴半长 $R+2$、横向半宽 $\delta R+2$ 的细管 $S$。由[共同观测集上的同号预测](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)，命中概率至多
$$
            2G(x-y)^{-1}
             \|\mathbb E[s_x^1\mid s_S]\|_2
             \|\mathbb E[s_y^1\mid s_S]\|_2 .
$$
对 $S$ 上中心化二阶范数一的测试和 $s_x^1$，在两者中间作反射 Cauchy。磁端的反射平方范数至多 $C g(R)$。管端与其镜像在长轴方向有固定正比例间隙。该端的反射平方范数至多 $C/\log(2+1/\delta)$，见[细管的远距反射平方 (8) 后的推导](../../../ising-to-o-n/work/ising-ii/tube.md#用平均控制未平均的预测)，那里法向允许取长轴。另一端同理。故
$$
    \mathbb P_{xy}(\gamma\cap S\ne\varnothing)
                 \le C/\log(2+1/\delta),\qquad
    \mathbb E_{xy}|L(\psi,\varphi_\delta)|^p
                 \ge c_p \log^{p-1}(2+1/\delta).
$$
在固定支撑的连续横窗上用完备范数
$$
       \|\varphi\|_\infty+
         \sup_{0<|u-v|\le1}
          \log^\alpha(2+1/|u-v|)\,|\varphi(u)-\varphi(v)|.
$$
$\varphi_\delta$ 在此范数下至多 $C_\alpha\log^\alpha(2+1/\delta)$，分别对距离小于和大于 $\delta$ 用 Lipschitz 常数及上确界即可。再用一次一致有界原理，得到体积窗的断言。

## 还缺什么

所有读数都对一条开迹取矩，闭圈已由条件期望消去。若在任一上述窗类上另有开迹矩的一致上界，便可排除 (1) 的流消失。尤其若固定体积窗这一类的各个 $p$ 阶矩均有上界，即使常数依赖横窗也够。本页未得到这个方向的界。不能把整面净通过次数一当成任意子面上的逐样本上界。一条路径可反复出入小方片，同号仅对期望成立。
