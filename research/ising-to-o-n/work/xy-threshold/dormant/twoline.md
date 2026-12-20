# 同点两源的触点几何及剩余流的共同平移

取[剩余部分](residual.md)的三维最近邻铁磁 XY 自由极限。写 $\mathcal L$ 为非零剩余流，$\mathcal Q$ 为普通单源，$\mathcal R$ 为真空。$h(i)=\mathcal L_i(1)$，$G$ 为普通二点，$H(i,j)$ 为[另一枚远端](inward.md#结论)给出的二荷系数。以下推导待复核。

## 两种方向下的估计

设 $\mathcal S_i,\mathcal T_i$ 各是一份剩余流或普通单源，质量函数写作 $s(i),t(i)$。两份的起始位置 $i,j$ 可以不同。在两份独立流的合并箭头上作逐点均匀配对，允许第二份箭头先全部反号。保留和或差方向的外腿 $i,j$，即使两腿重合且反号也先按标号计。

令 $D_*$ 为所有未处在有限闭圈中的箭头轨道经过的点，包括全部外腿开迹和任何无穷轨道。也把外腿所在处计入。写 $N_*(x)$ 为 $x\in D_*$ 的质量，分母**未除去** $s(i)t(j)$。置
$$
                 a=G(i-x)s(x)t(j),\qquad b=G(j-x)t(x)s(i).
$$
则两种方向都有
$$
       \boxed{\qquad
              (\sqrt a-\sqrt b)^2\le N_*(x)\le(\sqrt a+\sqrt b)^2 .
       \qquad}                                                       \tag{1}
$$
无须知道 $\mathcal L$ 是否有平凡尾代数。

若 $i=j$，差方向将两外腿消掉，只读双向无穷线。用 $\mathcal L_i\otimes\mathcal Q_i$ 时，原先的[下界 (3)](inward.md#结论)实际为等式
$$
       \boxed{\quad
          (\mathcal L_i\otimes\mathcal Q_i)(x\text{ 在差向双向无穷线上})
                    =G(i-x) H(i,x).
       \quad}                                                        \tag{2}
$$
此处没有把同点的出入外腿错误地当成必属于无穷线。

## 触点圈的向量

给 $x$ 固定，采用[有限圈的平方积分](balance.md#触点圈的平方范数)。在读取方向上披露所有触 $x$ 的有限圈及其在另一方向的取向。相应的正测度写 $\rho_x$，剩余资料为 $q,p$，其中 $p_x=0$。取
$$
       e=\mathcal R_q(W_p),\qquad
       S_i=\mathcal S_{q+i}(W_p),\qquad
       T_j=\mathcal T_{q+j}(W_p),
       \qquad
       W_p=\prod_{u\to v}(p_up_v)^{n_{uv}} .
$$
这里 $\mathcal R_q$ 为质量 $c(q)$ 的固定中性流。令 $U$ 将披露中另一套取向全部反号，即 $q\mapsto-q$，$p$ 不变。它是 $L^2(\rho_x)$ 中保 $e$ 的等距对合。令 $V$ 在和方向时为 $U$，在差方向时为恒等算子。由[删圈计算](balance.md#触点圈的平方范数)有
$$
 \begin{aligned}
   &\|e\|=1,\qquad \|S_i\|\le s(i),\qquad \|T_j\|\le t(j),\\
   &\langle p_i S_i,e\rangle =s(i)-G(i-x)s(x),\qquad
    \langle p_j T_j,e\rangle =t(j)-G(j-x)t(x),\\
   &\langle p_i S_i,V(p_j T_j)\rangle =s(i)t(j)-N_*(x).
 \end{aligned}                                                       \tag{3}
$$
为说明最后一式，触点轨道若全是有限圈，则去掉它们以后余图中的两源仍各有一枚标签，配对分母积分给出 $p_i p_j$。当读和方向时，披露圈在两份物理流中引起的剩余荷校正相反，故用 $S_i(q)T_j(-q)$。读差方向时两校正相同。若 $x$ 等于任一外腿点，此内积为零，与规定一致。前两式的平方范数只用了两份同类流在差方向触点全有限的质量至多为总质量；乘真空时则由[实际命中](residual.md#实际配对的传递)得到单访等式。

由 (3)，$\|p_i S_i-s(i)e\|^2\le 2s(i)G(i-x)s(x)$，另一向量同理。对最后一行在这两个参考向量处展开，得 $|N_*(x)-a-b|\le2\sqrt{ab}$，即为 (1)。

## 取普通端到无穷远

在 (3) 的读差实验中令 $i=j$，两端相消而非保留。此时触点轨道全有限的质量为 $\langle S_i,T_i\rangle$，因为没有留下外腿。取 $S_i$ 为剩余向量，$T_i$ 为普通向量。对固定 $w$ 引入
$$
                 V_w=p_w\,\frac{\mathcal R_{q+i-w}(W_p)}{G(i-w)} .
$$
由[普通差向的弱极限](../../embedding/association/difference-line.md#差方向有限圈的-gram-表示)，$V_w\rightharpoonup T_i$。在差向取 $\mathcal L_i$ 和 $\mathcal R_{i-w}/G(i-w)$ 时只留 $w$ 处一枚外腿，故
$$
    \langle S_i,V_w\rangle
             =h(i)-\frac{G(i-x)L(i+x-w)}{G(i-w)} .
$$
确实该合并律无额外无穷线，可用[固定负端命中公式 (6)](inward.md#先加固定的负端)。送远 $w$，利用 $G(i-w)/G(w)\to1$ 和 $H$ 的定义得 (2)。

## 两种大小

固定 $i=j$，令 $A_l$ 遍历原温度的[好壳](residual.md#结论)，$d_l=\sum_{A_l}G$。由 (1) 和 $h$ 在好壳上平均趋零，有
$$
 \begin{aligned}
   (\mathcal L_i\otimes\mathcal L_i)(|D_*\cap A_l|)&=o(d_l),\\
   (\mathcal L_i\otimes\mathcal Q_i)(|D_*\cap A_l|)
                                       &=(h(i)+o(1))d_l .
 \end{aligned}                                                       \tag{4}
$$
两式均对和方向及保留外腿的差方向成立。对不留外腿的差方向，第一式由 $0\le p_i\le1$ 及 (3) 中非负向量直接放大至保留外腿的情形，第二式则由 (2) 和
$|H(i,x)-h(i)|\le h(x)$ 得到。换成 $i$ 的固定平移只需普通二点的固定平移比和 $G$ 的好壳比较。这里不从一阶矩下界直接推出概率下界。

此外有一个不需要选择好壳的平均估计。对任意满足[平移条件 (2)](balance.md#结论)的权，记 $t_x=b_n(x)h(x)$，则
$$
                  \boxed{\quad
               \sum_x b_n(x) H(x,x)\longrightarrow0 .
                  \quad}                                             \tag{5}
$$
按概率 $t_x$ 取 $x$ 后，在 $x$ 处抽归一剩余和普通各一份流，平移到原点。第一份局部趋于普通流，第二份始终是独立的普通流，故给定半边后作差向配对也局部收敛。原点在双向无穷线上的概率是未闭合至有限步的上确时间极限，因而上半连续。两份普通流中这一概率为零，得 (5)。由能量检验中换腿 (9) 的下界，有 $|h(x+v)-h(x)|\le H(x,x+v)$。对固定 $v$，还可将 (5) 加强为
$$
           \sum_x b_n(x)H(x,x+v)\to0,\qquad
           \sum_x b_n(x)|h(x+v)-h(x)|\to0.                            \tag{6}
$$
事实上在 (2) 用 $i=x$，读 $x+v$ 处双向无穷线，普通流极限下仍为零，除去固定的 $G(v)>0$ 即可。(6) 的绝对值在平均号内。
